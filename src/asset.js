// Standalone exports include a local resource dictionary before the app module.
export function asset(file) {
  return window.smallHnuAssets?.[file] ?? './' + file
}
