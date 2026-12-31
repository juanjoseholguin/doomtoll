// Aplica el ambiente de un nivel (cielo, niebla, luces de gelatina, agua) y monta su escenario.
import * as T from 'three'; import { U, V, waterMat } from './gfx.js'; import { LEVELS, make } from './levels.js';
export async function enter(st, id, prog) {
  const L = LEVELS[id], s = (u, a) => u.value.set(...a); s(U.sun, L.sun); U.sun.value.normalize(); s(U.sunC, L.sunC); s(U.skyA, L.sky); s(U.gndA, L.gnd); s(U.fogC, L.fog); s(U.fogS, L.fogS); U.fogD.value = L.fogD; U.fogH.value.set(...L.fogH); s(U.gelA, L.gel[0]); s(U.gelB, L.gel[1]); s(U.topC, L.top); U.wet.value = L.wet; U.inside.value = L.inside || 0; st.sky({ dawn: 0, ...L.s }); st.mV.uniforms.dens.value = L.dens; const g = st.mC.uniforms; g.expo.value = L.expo; g.grS.value.set(...L.gr[0]); g.grH.value.set(...L.gr[1]);
  const b = await make(st, id, prog); b.L = L; b.id = id; st.shadeWorld(L.box);
  if (L.water) { const m = waterMat(st); m.uniforms.col.value.set(...L.water[1]); const w = new T.Mesh(new T.PlaneGeometry(420, 420), m); w.rotation.x = -Math.PI / 2; w.position.set(-40, L.water[0], -60); w.updateMatrixWorld(); w.renderOrder = 1; st.fx.add(w); b.water = w; }
  return b;
}
export function leave(st, b) { if (b.water) { st.fx.remove(b.water); b.water.geometry.dispose(); b.water.material.dispose(); } b.dispose(st); }
