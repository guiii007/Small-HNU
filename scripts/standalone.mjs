/** Produce a single offline HTML file for browsers without a local HTTP server. */
import { build } from 'vite'
import { mkdir, readFile, writeFile } from 'node:fs/promises'

import { audit, illustrations, models } from './check-build.mjs'

await audit('public')
const built = await build({
  configFile: false,
  base: './',
  build: {
    write: false,
    modulePreload: false,
    rollupOptions: { output: { inlineDynamicImports: true } },
  },
})
const [html, css, js] = ['.html', '.css', '.js'].map((ext) =>
  built.output.find((item) => item.fileName.endsWith(ext)),
)
async function data(file, mime) {
  return 'data:' + mime + ';base64,' + (await readFile('public/' + file)).toString('base64')
}
const resources = {}
for (const file of illustrations) resources[file] = await data(file, 'image/webp')
for (const file of models) resources[file] = await data(file, 'model/gltf-binary')
const licenses = await Promise.all(
  ['THIRD_PARTY_NOTICES.txt', 'fonts/OFL.txt'].map((file) => readFile('public/' + file, 'utf8')),
)
const style = css.source.replaceAll('../fonts/title.ttf', await data('fonts/title.ttf', 'font/ttf'))
const result = html.source
  .replaceAll('./seal.svg', await data('seal.svg', 'image/svg+xml'))
  .replace(/<link rel="stylesheet"[^>]*>/, () => `<style>${style}</style>`)
  .replace(
    /<script type="module"[^>]*><\/script>/,
    () =>
      `<script>window.smallHnuAssets=${JSON.stringify(resources)}</script>
    <script type="module">${js.code.replaceAll('</script', '<\\/script')}</script>`,
  )
  .replace('</body>', () => `<!--\n${licenses.join('\n').replaceAll('--', '–')}\n-->\n</body>`)
await mkdir('build', { recursive: true })
await writeFile('build/Small-HNU.html', result)
console.log('build/Small-HNU.html', Buffer.byteLength(result), 'bytes')
