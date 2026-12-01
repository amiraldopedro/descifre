/**
 * Camada de cinema dos documentários: uma cena do roteiro = uma sequência de PLANOS com corte seco,
 * câmera de cinema (push, pan, grua, mão), closes com reação, planos de detalhe, tarjas, grão e cor.
 *
 * No roteiro:
 * {"tipo":"cinema","grade":"noite","planos":[
 *   {"tiro":"lugar","ate":0.4,"camera":"push","lugar":"ferrovia","hora":"dourado","figuras":[...]},
 *   {"tiro":"close","ate":0.75,"camera":"mao","rosto":{"cabelo":"lateral","barba":"costeleta"},"expressao":"serio","para":"medo","quando":0.5,"enquadra":"close"},
 *   {"tiro":"detalhe","objeto":"barra","camera":"pull","flash":true},
 *   {"tiro":"medio","figura":{"traje":"campones","pose":"apontando"},"lugar":"ferrovia","hora":"noite"},
 *   {"tiro":"texto","texto":"13 DE SETEMBRO DE 1848"}, {"tiro":"preto","texto":"..."},
 *   {"tiro":"sobmedida","nome":"cabeca/regiao","props":{...}}, {"tiro":"cena3d","nome":"tunel"}
 * ]}
 *  ate: proporção da FALA em que o plano termina (o último vai até o fim da cena)
 *  camera: push (padrão) | pull | pan-esq | pan-dir | tilt | grua | mao | fixa · forca: 0.5..2
 *  marcas: [{"tipo":"nome"|"idade"|"data","txt":"PHINEAS GAGE","x":14,"y":16}] (x, y em %)
 *  grade (na animação): noite | dourado | frio | sangue | nenhum
 */
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { Cena3D } from "../3d/cenas3d";
import { SOB_MEDIDA } from "../sob-medida";
import { Figura, type PropsFigura } from "../ilustra/Figura";
import { COR, FONTE_TEXTO, FONTE_TITULO } from "../tema";
import { Objeto } from "./Objetos";
import { Rosto, type PropsRosto, type Expressao } from "./Rosto";

export type Plano = {
  tiro: "lugar" | "close" | "medio" | "detalhe" | "preto" | "texto" | "sobmedida" | "cena3d";
  ate?: number;
  camera?: "push" | "pull" | "pan-esq" | "pan-dir" | "tilt" | "grua" | "mao" | "fixa";
  forca?: number;
  flash?: boolean;
  fade?: boolean;
  marcas?: { tipo: "nome" | "idade" | "data" | "livre"; txt: string; x: number; y: number }[];
  // lugar / medio
  lugar?: string; hora?: string; figuras?: unknown[]; pessoa?: string; luz?: boolean | "esquerda" | "direita"; multidao?: unknown;
  // close
  rosto?: Omit<PropsRosto, "expressao" | "para" | "quando">; expressao?: Expressao; para?: Expressao; quando?: number; enquadra?: "close" | "medio" | "extremo"; fundo?: "escuro" | "lugar";
  // medio
  figura?: PropsFigura; lado?: "esquerda" | "direita" | "centro";
  // detalhe
  objeto?: string;
  // texto / preto
  texto?: string; sub?: string;
  // sobmedida / cena3d
  nome?: string; props?: Record<string, unknown>;
  sons?: { som: string; p?: number; vol?: number }[];
};

const LugarBase = SOB_MEDIDA["cenario/lugar"]?.default;
// No vertical, o cenário (1920x1080) é escalado para cobrir 1080x1920, centrado no chão da cena.
const Lugar: typeof LugarBase = LugarBase && ((pp: any) => {
  const { width, height } = useVideoConfig();
  if (!(height > width)) return <LugarBase {...pp} />;
  const esc = height / 1080 * 1.0;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <div style={{ position: "absolute", left: "50%", top: 0, width: 1920, height: 1080, transform: `translateX(-50%) translateX(${(pp.desloca ?? 0)}px) scale(${esc})`, transformOrigin: "top center" }}>
        <LugarBase {...pp} vertical={false} />
      </div>
    </AbsoluteFill>
  );
});
const ease = Easing.bezier(0.33, 0, 0.2, 1);
const ruido = (x: number, s = 0) => {
  const i = Math.floor(x), fr = x - i;
  const h = (n: number) => Math.sin((n + s * 131) * 12.9898) * 43758.5453 % 1;
  const u = fr * fr * (3 - 2 * fr);
  return (h(i) + (h(i + 1) - h(i)) * u) * 2 - 1;
};

const transformCamera = (camera: Plano["camera"], k: number, f: number, forca = 1) => {
  const e = ease(k);
  switch (camera) {
    case "pull": return `scale(${1.16 - 0.14 * e * forca})`;
    case "pan-esq": return `scale(1.1) translateX(${(60 - 120 * e) * forca}px)`;
    case "pan-dir": return `scale(1.1) translateX(${(-60 + 120 * e) * forca}px)`;
    case "tilt": return `scale(1.12) translateY(${(50 - 100 * e) * forca}px)`;
    case "grua": return `scale(${1.22 - 0.2 * e * forca}) translateY(${(-70 + 90 * e) * forca}px)`;
    case "mao": return `scale(1.06) translate(${ruido(f / 9, 1) * 7 * forca}px, ${ruido(f / 11, 2) * 5 * forca}px) rotate(${ruido(f / 17, 3) * 0.4 * forca}deg)`;
    case "fixa": return "none";
    default: return `scale(${1 + 0.13 * e * forca})`;
  }
};

const GRADES: Record<string, React.CSSProperties> = {
  noite: { background: "#14318F", mixBlendMode: "multiply", opacity: 0.35 },
  dourado: { background: "#FF9A4D", mixBlendMode: "soft-light", opacity: 0.45 },
  frio: { background: "#5BE0FF", mixBlendMode: "soft-light", opacity: 0.35 },
  sangue: { background: "#FF3B4E", mixBlendMode: "multiply", opacity: 0.3 },
};

const FundoClose: React.FC<{ luz: "esquerda" | "direita"; f: number; tom?: string }> = ({ luz, f, tom = "#070F33" }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at ${luz === "esquerda" ? 18 : 82}% 30%, #2A3F8F 0%, ${tom} 55%, #02040F 100%)` }}>
    {/* feixe de luz dura */}
    <div style={{ position: "absolute", left: luz === "esquerda" ? -400 : 1100, top: -300, width: 1200, height: 1700, background: "linear-gradient(180deg, rgba(255,226,180,.22), rgba(255,226,180,0) 70%)", transform: `rotate(${luz === "esquerda" ? 28 : -28}deg)`, filter: "blur(30px)" }} />
    {/* poeira */}
    {Array.from({ length: 26 }).map((_, i) => {
      const x = ((i * 173) % 1920) + Math.sin(f / 40 + i) * 30, y = ((i * 311 + f * (0.3 + (i % 3) * 0.2)) % 1200) - 60;
      return <div key={i} style={{ position: "absolute", left: x, top: y, width: 3 + (i % 3), height: 3 + (i % 3), borderRadius: 9, background: "#FFE9C8", opacity: 0.25 + ((i * 7) % 5) * 0.1 }} />;
    })}
  </AbsoluteFill>
);

const Marca: React.FC<{ m: NonNullable<Plano["marcas"]>[number]; k: number }> = ({ m, k }) => {
  const cor = m.tipo === "nome" ? COR.vermelho : m.tipo === "idade" ? COR.amarelo : COR.ciano;
  return (
    <div style={{ position: "absolute", left: `${m.x}%`, top: `${m.y}%`, transform: `translateX(${(1 - k) * -30}px)`, opacity: k, display: "flex", alignItems: "center", gap: 14 }}>
      <div style={{ width: 6, height: 54, background: cor }} />
      <div style={{ fontFamily: FONTE_TITULO, fontWeight: 800, fontSize: m.tipo === "nome" ? 40 : 30, color: COR.branco, letterSpacing: 3, textShadow: "0 4px 18px rgba(0,0,0,.8)", background: "rgba(7,15,51,.55)", padding: "8px 18px", borderRadius: 8 }}>
        {m.txt}
      </div>
    </div>
  );
};

const PlanoView: React.FC<{ p: Plano; dur: number; falando: boolean; vertical: boolean; seed: number }> = ({ p, dur, falando, vertical, seed }) => {
  const f = useCurrentFrame();
  const k = Math.min(1, f / Math.max(1, dur));
  const cam = transformCamera(p.camera, k, f, p.forca);
  const luz = (p.rosto?.luz ?? (typeof p.luz === "string" ? p.luz : "esquerda")) as "esquerda" | "direita";
  const quando = Math.round((p.quando ?? 0.5) * dur);
  let conteudo: React.ReactNode = null;
  if (p.tiro === "lugar" && Lugar) conteudo = <Lugar dur={dur} fala={dur} falando={falando} vertical={vertical} props={{ lugar: p.lugar, hora: p.hora, figuras: p.figuras, pessoa: p.pessoa, luz: p.luz === true, multidao: p.multidao }} />;
  if (p.tiro === "close") {
    const esc = (p.enquadra === "extremo" ? 2.4 : p.enquadra === "medio" ? 1.15 : 1.5) * (vertical ? 1.35 : 1);
    const dy = (p.enquadra === "extremo" ? 120 : p.enquadra === "medio" ? 60 : 30) + (vertical ? -140 : 0);
    conteudo = (
      <AbsoluteFill>
        {p.fundo === "lugar" && Lugar ? (
          <AbsoluteFill style={{ filter: "blur(6px) brightness(.55)", transform: "scale(1.08)" }}>
            <Lugar dur={dur} fala={dur} falando={falando} vertical={vertical} props={{ lugar: p.lugar, hora: p.hora }} />
          </AbsoluteFill>
        ) : <FundoClose luz={luz} f={f} />}
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ transform: `translateY(${dy}px) scale(${esc})`, filter: "drop-shadow(0 30px 60px rgba(0,0,0,.6))" }}>
            <Rosto {...(p.rosto ?? {})} luz={luz} expressao={p.expressao ?? "neutro"} para={p.para} quando={quando} falando={falando && !!p.rosto?.falando} seed={p.rosto?.seed ?? seed} />
          </div>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  if (p.tiro === "medio") {
    const x = p.lado === "esquerda" ? "22%" : p.lado === "direita" ? "78%" : "50%";
    conteudo = (
      <AbsoluteFill>
        {Lugar && (
          <AbsoluteFill style={{ filter: "brightness(.7)" }}>
            <Lugar dur={dur} fala={dur} falando={falando} vertical={vertical} props={{ lugar: p.lugar ?? "universidade", hora: p.hora ?? "noite", luz: p.luz === true }} />
          </AbsoluteFill>
        )}
        <div style={{ position: "absolute", left: x, bottom: -520, width: 520, height: 1170, transform: "translateX(-50%)", filter: "drop-shadow(0 20px 40px rgba(0,0,0,.6))" }}>
          <Figura {...(p.figura ?? {})} luz={luz} seed={p.figura?.seed ?? seed} />
        </div>
      </AbsoluteFill>
    );
  }
  if (p.tiro === "detalhe") conteudo = (
    <AbsoluteFill>
      <FundoClose luz={luz} f={f} tom="#050A26" />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ transform: "scale(1.5)", filter: "drop-shadow(0 30px 50px rgba(0,0,0,.7))" }}>
          <Objeto nome={p.objeto ?? "barra"} p={k} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
  if (p.tiro === "preto") conteudo = (
    <AbsoluteFill style={{ background: "#000", alignItems: "center", justifyContent: "center" }}>
      {p.texto && <div style={{ fontFamily: FONTE_TEXTO, fontWeight: 600, fontSize: 46, color: "#C9D0FF", letterSpacing: 2, opacity: interpolate(f, [4, 18], [0, 1], { extrapolateRight: "clamp" }) }}>{p.texto}</div>}
    </AbsoluteFill>
  );
  if (p.tiro === "texto") {
    const kk = interpolate(f, [0, 14], [0, 1], { extrapolateRight: "clamp", easing: ease });
    conteudo = (
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, #0F1E5A 0%, #02040F 80%)", alignItems: "center", justifyContent: "center" }}>
        <div style={{ fontFamily: FONTE_TITULO, fontWeight: 900, fontSize: 92, color: COR.branco, letterSpacing: 6, textAlign: "center", transform: `scale(${0.96 + 0.04 * kk})`, opacity: kk, textShadow: "0 10px 40px rgba(0,0,0,.8)" }}>
          {p.texto}
          {p.sub && <div style={{ fontFamily: FONTE_TEXTO, fontWeight: 600, fontSize: 40, color: COR.ciano, letterSpacing: 4, marginTop: 20 }}>{p.sub}</div>}
        </div>
      </AbsoluteFill>
    );
  }
  if (p.tiro === "sobmedida" && p.nome && SOB_MEDIDA[p.nome]) {
    const C = SOB_MEDIDA[p.nome].default;
    conteudo = <C dur={dur} fala={dur} falando={falando} vertical={vertical} props={p.props ?? {}} />;
  }
  if (p.tiro === "cena3d" && p.nome) conteudo = <Cena3D nome={p.nome} texto={p.texto} dur={dur} vertical={vertical} />;

  const flash = p.flash ? interpolate(f, [0, 2, 10], [1, 0.8, 0], { extrapolateRight: "clamp" }) : 0;
  const fade = p.fade ? interpolate(f, [0, 16], [1, 0], { extrapolateRight: "clamp" }) : 0;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: cam, transformOrigin: "50% 50%" }}>{conteudo}</AbsoluteFill>
      {(p.marcas ?? []).map((m, i) => <Marca key={i} m={m} k={interpolate(f, [8 + i * 6, 20 + i * 6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />)}
      {flash > 0 && <AbsoluteFill style={{ background: "#FFF4E0", opacity: flash }} />}
      {fade > 0 && <AbsoluteFill style={{ background: "#000", opacity: fade }} />}
    </AbsoluteFill>
  );
};

export const Cinema: React.FC<{ planos: Plano[]; grade?: string; fala: number; dur: number; falando: boolean; seed: number }> = ({ planos, grade = "noite", fala, dur, falando, seed }) => {
  const f = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const vertical = height > width;
  // limites dos planos em frames
  const lim: number[] = [];
  let ini = 0;
  planos.forEach((p, i) => {
    const fim = i === planos.length - 1 || p.ate === undefined ? (i === planos.length - 1 ? dur : Math.round(((i + 1) / planos.length) * fala)) : Math.round(p.ate * fala);
    lim.push(ini); ini = Math.max(ini + 1, fim);
  });
  let idx = 0;
  for (let i = 0; i < planos.length; i++) if (f >= lim[i]) idx = i;
  const p = planos[idx];
  const inicio = lim[idx], fim = idx + 1 < planos.length ? lim[idx + 1] : dur;
  const tarja = vertical ? 0 : 64;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ transform: `translateY(0px)` }}>
        {/* o plano recomeça do frame 0 a cada corte */}
        <PlanoOffset inicio={inicio}>
          <PlanoView p={p} dur={Math.max(1, fim - inicio)} falando={falando} vertical={vertical} seed={seed + idx} />
        </PlanoOffset>
      </AbsoluteFill>
      {GRADES[grade] && <AbsoluteFill style={{ ...GRADES[grade], pointerEvents: "none" }} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 48%, rgba(0,0,0,.62) 100%)" }} />
      <Grao f={f} />
      {tarja > 0 && (
        <>
          <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: tarja, background: "#000" }} />
          <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: tarja, background: "#000" }} />
        </>
      )}
    </AbsoluteFill>
  );
};

/** Faz o filho enxergar o frame contado a partir do início do plano (corte seco). */
import { Sequence } from "remotion";
const PlanoOffset: React.FC<{ inicio: number; children: React.ReactNode }> = ({ inicio, children }) => (
  <Sequence from={inicio} layout="none">{children}</Sequence>
);

const Grao: React.FC<{ f: number }> = ({ f }) => (
  <svg width="100%" height="100%" style={{ position: "absolute", inset: 0, opacity: 0.09, mixBlendMode: "overlay", pointerEvents: "none" }}>
    <filter id={`grao${f % 6}`}>
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={f % 6} stitchTiles="stitch" />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <rect width="100%" height="100%" filter={`url(#grao${f % 6})`} />
  </svg>
);
