// Blender #354453 after 8-bit linear GLB vertex color quantisation. Keep
// neighbouring shades in metal grilles and clothing dark on both render paths.
export const glass = 'vec3(9.0, 15.0, 22.0) / 255.0'
import * as THREE from 'three'

// The proxy consists of flat-shaded faces. For these faces a single
// vertex illumination per corner is enough, with no per-pixel light loop.
export function motionMaterial(dusk, sky, sun) {
  const uniforms = {
    dusk,
    direction: { value: new THREE.Vector3() },
  }
  for (const name of ['sky', 'ground', 'sun']) {
    uniforms[name] = { value: new THREE.Color() }
  }
  const mat = new THREE.ShaderMaterial({
    side: THREE.DoubleSide,
    vertexColors: true,
    uniforms,
    // This mesh has no non-uniformly shaded faces. Match hemisphere,
    // direct diffuse and the two-sided normals of the detailed model.
    // The proxy writes sRGB directly to the transparent canvas.
    vertexShader: `
      uniform vec3 sky, ground, sun, direction;
      uniform float dusk;
      varying vec3 rgb;
      void main(){
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.);
        vec3 n = normalize(normalMatrix * normal);
        n = (n.z < 0. ? -n : n) * mat3(viewMatrix);
        float lit = max(0., dot(n, direction));
        vec3 pigment = color.rgb;
        float glass = 1. - step(.0018, distance(pigment, ${glass}));
        vec3 linear = pigment * (mix(ground, sky, n.y *.5 + .5) + sun * lit);
        linear += dusk * glass * vec3(1.3,.49,.08);
        rgb = clamp(1.055 * pow(max(linear,vec3(0.)), vec3(1.0/2.4)) - .055, 0., 1.);
      }
    `,
    fragmentShader: `varying vec3 rgb;
      void main() {gl_FragColor = vec4(rgb, 1.);}
    `,
  })
  mat.onBeforeRender = () => {
    uniforms.direction.value.subVectors(sun.position, sun.target.position).normalize()
    uniforms.sky.value.copy(sky.color).multiplyScalar(sky.intensity / Math.PI)
    uniforms.ground.value.copy(sky.groundColor).multiplyScalar(sky.intensity / Math.PI)
    uniforms.sun.value.copy(sun.color).multiplyScalar(sun.intensity / Math.PI)
  }
  return mat
}
