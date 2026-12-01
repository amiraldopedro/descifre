/**
 * Cena 3D "dentro da sua cabeça": cabeça transparente com o cérebro, uma região que acende
 * (ou é retirada) e, se pedido, o objeto que entra no crânio. Serve para toda a série
 * "E se fosse a sua cabeça?" e para os Shorts dela. Funciona deitado (1920x1080) e em pé.
 *
 * {"tipo":"sobmedida","nome":"cabeca/regiao","props":{...}}
 *  regiao:  "frontal" | "frontal-esq" | "hipocampo" | "hemisferio-esq" | "visual" | "tudo" | "nenhuma" (padrão frontal)
 *  acao:    "acender" (padrão: a região brilha) | "apagar" (brilha e depois some, como se fosse retirada)
 *  objeto:  "barra" (barra de ferro atravessa da bochecha ao topo, caso Phineas Gage)
 *         | "picador" (haste fina entra por cima do olho, lobotomia transorbital) | "raios" (faíscas em volta, Tesla)
 *  quando:  proporção da fala em que a ação acontece (padrão 0.35)
 *  rotulo:  texto da etiqueta (ex.: "LOBO FRONTAL") · cor: "vermelho" | "ciano" | "amarelo"
 *  giro:    velocidade da órbita da câmera (padrão 1)
 *
 * Fala de referência: "A barra entrou embaixo do olho esquerdo e saiu pelo topo da cabeça."
 *  p 0.35 a barra cruza o crânio · p 0.5 a região acende · rótulo aparece junto
 */
import React from "react";
import * as THREE from "three";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CabecaLowPoly, CameraFixa, CerebroLowPoly, entre, Palco3D, TunelParticulas } from "../../3d/kit";
import { COR, FONTE_TITULO } from "../../tema";
import type { PropsSobMedida, SomCena } from "../tipos";

export const vertical = true;
export const sons: SomCena[] = [
  { som: "whoosh_lento", p: 0.0, vol: 0.5 },
  { som: "impacto", p: 0.35, vol: 0.9, fase: "barra" },
  { som: "zap", p: 0.35, vol: 0.8, fase: "raios" },
  { som: "mecanico", p: 0.35, vol: 0.6, fase: "picador" },
  { som: "brilho", p: 0.5, vol: 0.6 },
];

type V3 = [number, number, number];

// posições no espaço do cérebro (antes da escala 0.55 que a cabeça aplica). Frente = +z.
const REGIOES: Record<string, { pos: V3; esc: V3 }[]> = {
  frontal: [{ pos: [-0.9, 0.35, 1.05], esc: [0.8, 0.85, 0.75] }, { pos: [0.9, 0.35, 1.05], esc: [0.8, 0.85, 0.75] }],
  "frontal-esq": [{ pos: [-0.9, 0.3, 1.05], esc: [0.85, 0.9, 0.8] }],
  hipocampo: [{ pos: [-0.75, -0.45, 0.1], esc: [0.28, 0.22, 0.6] }, { pos: [0.75, -0.45, 0.1], esc: [0.28, 0.22, 0.6] }],
  "hemisferio-esq": [{ pos: [-0.95, 0.15, 0], esc: [1.1, 1.15, 1.7] }],
  visual: [{ pos: [-0.6, 0.1, -1.35], esc: [0.55, 0.6, 0.4] }, { pos: [0.6, 0.1, -1.35], esc: [0.55, 0.6, 0.4] }],
  tudo: [{ pos: [0, 0.15, 0], esc: [2.1, 1.2, 1.75] }],
};
const CORES: Record<string, string> = { vermelho: COR.vermelho, ciano: COR.ciano, amarelo: COR.amarelo };

/** Barra de ferro: 1,1 m, entra embaixo da bochecha esquerda e sai pelo topo, um pouco à frente. */
const Barra: React.FC<{ t: number }> = ({ t }) => {
  const a = new THREE.Vector3(-0.55, -1.0, 1.05), b = new THREE.Vector3(-0.15, 2.0, 0.3);
  const u = b.clone().sub(a).normalize();
  const L = b.distanceTo(a);
  const comp = 3.2;
  // a ponta sai de 1,5 antes da bochecha e para 1,6 acima do topo (fica cravada na saída por um instante)
  const s = interpolate(t, [0, 0.6, 1], [-1.5, L + 1.2, L + 1.6]);
  const centro = a.clone().add(u.clone().multiplyScalar(s - comp / 2));
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), u);
  const e = new THREE.Euler().setFromQuaternion(q);
  return (
    <group position={[centro.x, centro.y, centro.z]} rotation={[e.x, e.y, e.z]}>
      <mesh renderOrder={10}>
        <cylinderGeometry args={[0.1, 0.06, comp, 10]} />
        <meshStandardMaterial color="#C3CAD8" metalness={0.7} roughness={0.3} emissive="#5A6478" emissiveIntensity={0.6} flatShading />
      </mesh>
      <mesh position={[0, comp / 2 + 0.16, 0]} renderOrder={10}>
        <coneGeometry args={[0.06, 0.32, 10]} />
        <meshStandardMaterial color="#DDE3EE" metalness={0.7} roughness={0.3} emissive="#5A6478" emissiveIntensity={0.6} flatShading />
      </mesh>
    </group>
  );
};

/** Picador: haste fina que entra por cima do olho, inclinada para cima. */
const Picador: React.FC<{ t: number }> = ({ t }) => {
  const entra = interpolate(t, [0, 1], [1.6, 0.35]);
  return (
    <group position={[-0.32, -0.15, 1.55]} rotation={[-0.55, 0, 0]}>
      <group position={[0, 0, entra]}>
        <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, -0.6]}>
          <cylinderGeometry args={[0.018, 0.006, 1.6, 6]} />
          <meshStandardMaterial color="#C9D0DE" metalness={0.9} roughness={0.25} />
        </mesh>
        <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.45]}>
          <cylinderGeometry args={[0.07, 0.07, 0.6, 8]} />
          <meshStandardMaterial color="#3A2A1E" flatShading />
        </mesh>
      </group>
    </group>
  );
};

/** Faíscas elétricas em volta da cabeça (raios em zigue-zague determinísticos). */
const Raios: React.FC<{ f: number; forca: number }> = ({ f, forca }) => (
  <group>
    {Array.from({ length: 7 }).map((_, i) => {
      const vivo = Math.sin(f / 3 + i * 1.7) > 0.2 ? forca : 0;
      if (!vivo) return null;
      const ang = i * 0.9 + f * 0.02;
      const pts = Array.from({ length: 6 }).map((__, k) => {
        const r = 2.0 + k * 0.28;
        const j = Math.sin(f * 0.9 + i * 13 + k * 7) * 0.18;
        return [Math.cos(ang) * r + j, 0.6 + Math.sin(ang * 1.3) * 1.2 + j, Math.sin(ang) * r - j] as V3;
      });
      return pts.slice(1).map((p, k) => {
        const q = pts[k];
        const m: V3 = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2];
        const L = Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]);
        return (
          <mesh key={`${i}-${k}`} position={m} onUpdate={(o) => o.lookAt(p[0], p[1], p[2])}>
            <boxGeometry args={[0.03, 0.03, L]} />
            <meshBasicMaterial color={k % 2 ? COR.ciano : "#E8F7FF"} />
          </mesh>
        );
      });
    })}
  </group>
);

const Regiao: React.FC<PropsSobMedida> = ({ dur, fala, vertical: emPe, props }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const regiao = String(props.regiao ?? "frontal");
  const acao = String(props.acao ?? "acender");
  const objeto = props.objeto as string | undefined;
  const quando = (props.quando ?? 0.35) * fala;
  const cor = CORES[String(props.cor ?? "vermelho")] ?? COR.vermelho;
  const giro = Number(props.giro ?? 1);

  // tempos
  const tObj = entre(f, quando - 0.6 * fps, quando + 1.4 * fps); // objeto cruza e fica cravado um instante
  const acende = spring({ frame: f - quando - (objeto ? 0.25 * fps : 0), fps, config: { damping: 14, stiffness: 120 } });
  const some = acao === "apagar" ? entre(f, quando + 1.2 * fps, quando + 2.6 * fps) : 0;
  const tremor = objeto === "barra" ? Math.max(0, 1 - Math.abs(f - quando) / (0.5 * fps)) * 0.08 : 0;

  // câmera: órbita lenta + aproximação (de perfil para 3/4)
  const e = entre(f, 0, dur);
  const ang = 0.9 - e * 0.9 * giro;
  const raio = (emPe ? 7.6 : 8.2) - e * 0.9;
  const cam: V3 = [Math.sin(ang) * raio + Math.sin(f * 1.7) * tremor, 0.9 + Math.sin(f * 2.3) * tremor, Math.cos(ang) * raio];
  const alvo: V3 = [0, emPe ? -0.1 : 0.25, 0];
  const kRot = spring({ frame: f - quando - 0.3 * fps, fps, config: { damping: 10, stiffness: 160 } });
  const partes = REGIOES[regiao] ?? [];

  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, #14318F 0%, #070F33 70%)" }}>
      <Palco3D camera={cam} alvo={alvo} fov={emPe ? 50 : 38}>
        <CameraFixa posicao={cam} alvo={alvo} />
        <TunelParticulas quantidade={70} velocidade={0.03} raio={7} />
        <pointLight position={[3, 4, 4]} intensity={30} distance={20} color="#BFD6FF" />
        <pointLight position={[-4, -1, 2]} intensity={14} distance={16} color={COR.vermelho} />
        <CabecaLowPoly giro={0}>
          <group scale={0.55}>
            <CerebroLowPoly escala={1} cor={some > 0.5 ? "#3A2440" : acende > 0.3 && partes.length ? "#7A5A86" : COR.vermelho} brilho={0.2 + acende * 0.1 - some * 0.15} giro={0} faiscas={(objeto !== "barra" || f < quando) && some < 0.5} />
            {partes.map((r, i) => (
              <mesh key={i} position={r.pos} scale={r.esc.map((v) => v * (1 + acende * 0.05)) as V3} renderOrder={5}>
                <icosahedronGeometry args={[1, 1]} />
                <meshStandardMaterial
                  color={cor}
                  emissive={cor}
                  emissiveIntensity={0.7 + 0.5 * Math.sin(f / 5) ** 2}
                  flatShading
                  roughness={0.5}
                  transparent
                  opacity={0.85 * acende * (1 - some)}
                  depthTest={false}
                  depthWrite={false}
                />
              </mesh>
            ))}
          </group>
          {objeto === "barra" && <Barra t={tObj} />}
          {objeto === "picador" && <Picador t={entre(f, quando - 0.5 * fps, quando + 0.6 * fps)} />}
        </CabecaLowPoly>
        {objeto === "raios" && <Raios f={f} forca={entre(f, quando - 0.2 * fps, quando + 0.2 * fps)} />}
      </Palco3D>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,.6) 100%)" }} />
      {props.rotulo && (
        <div style={{ position: "absolute", top: emPe ? 200 : 90, width: "100%", textAlign: "center", transform: `scale(${kRot})` }}>
          <span
            style={{
              background: cor, color: cor === COR.vermelho ? COR.branco : COR.azulEscuro, fontFamily: FONTE_TITULO, fontWeight: 900,
              fontSize: emPe ? 72 : 62, padding: "10px 34px", borderRadius: 18, boxShadow: "0 10px 0 rgba(0,0,0,.35)", display: "inline-block",
              transform: `rotate(${interpolate(kRot, [0, 1], [-8, -2])}deg)`,
            }}
          >
            {String(props.rotulo)}
          </span>
        </div>
      )}
    </AbsoluteFill>
  );
};
export default Regiao;
