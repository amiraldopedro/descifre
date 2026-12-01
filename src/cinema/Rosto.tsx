/**
 * Rosto detalhado para closes de cinema (estilo animação documental, luz dura de um lado).
 * Desenhado em 600x720. As expressões são números (sobrancelha, pálpebra, boca), então uma
 * reação é uma interpolação suave de uma expressão para outra, não um corte.
 *
 * expressao: neutro | serio | medo | dor | raiva | surpresa | sorriso | triste | cansado | determinado | grito | fechado
 * cabelo: curto | repartido | baguncado | longo | careca | coque | lateral(1848)  · barba: nenhuma | costeleta | cheia | bigode | cavanhaque
 * chapeu: nenhum | boina | fedora | capotain | touca  · oculos: boolean · idade: 0..1 (rugas) · luz: esquerda | direita
 */
import React from "react";
import { interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";

export type Expressao = "neutro" | "serio" | "medo" | "dor" | "raiva" | "surpresa" | "sorriso" | "triste" | "cansado" | "determinado" | "grito" | "fechado";
export type PropsRosto = {
  expressao?: Expressao;
  para?: Expressao; // expressão final (reação)
  quando?: number; // frame em que a reação começa
  duracaoReacao?: number; // frames (padrão 14)
  falando?: boolean;
  olhando?: [number, number]; // -1..1 (x), -1..1 (y)
  luz?: "esquerda" | "direita";
  pele?: string;
  cabeloCor?: string;
  cabelo?: "curto" | "repartido" | "baguncado" | "longo" | "careca" | "coque" | "lateral";
  barba?: "nenhuma" | "costeleta" | "cheia" | "bigode" | "cavanhaque";
  chapeu?: "nenhum" | "boina" | "fedora" | "capotain" | "touca";
  oculos?: boolean;
  idade?: number;
  mulher?: boolean;
  seed?: number;
  suor?: boolean;
  sangue?: boolean; // ferimento na têmpora esquerda (Gage)
  tapaOlho?: boolean; // olho esquerdo fechado por cicatriz
};

type P = { sobY: number; sobAng: number; sobDentro: number; palp: number; palpInf: number; bocaAb: number; bocaCurva: number; bocaLarg: number; pupila: number; cabeca: number; dentes: number };
// sobY: sobrancelha sobe(+)/desce(-) · sobAng: pontas externas sobem(+) · sobDentro: parte interna sobe(+)/franze(-)
// palp: abertura do olho 0..1.3 · bocaAb: abertura 0..1 · bocaCurva: sorriso(+)/tristeza(-) · cabeca: inclinação em graus
const EXPR: Record<Expressao, P> = {
  neutro: { sobY: 0, sobAng: 0, sobDentro: 0, palp: 1, palpInf: 0, bocaAb: 0.05, bocaCurva: 0.05, bocaLarg: 1, pupila: 1, cabeca: 0, dentes: 0 },
  serio: { sobY: -4, sobAng: 0, sobDentro: -3, palp: 0.85, palpInf: 0.1, bocaAb: 0, bocaCurva: -0.15, bocaLarg: 1, pupila: 0.95, cabeca: 0, dentes: 0 },
  medo: { sobY: 16, sobAng: -6, sobDentro: 12, palp: 1.3, palpInf: 0, bocaAb: 0.45, bocaCurva: -0.5, bocaLarg: 0.85, pupila: 0.7, cabeca: -3, dentes: 0.5 },
  dor: { sobY: 6, sobAng: -10, sobDentro: 10, palp: 0.25, palpInf: 0.5, bocaAb: 0.5, bocaCurva: -0.7, bocaLarg: 1.1, pupila: 1, cabeca: 4, dentes: 1 },
  raiva: { sobY: -12, sobAng: 8, sobDentro: -16, palp: 0.75, palpInf: 0.3, bocaAb: 0.25, bocaCurva: -0.6, bocaLarg: 1.1, pupila: 0.8, cabeca: 2, dentes: 1 },
  surpresa: { sobY: 20, sobAng: 2, sobDentro: 6, palp: 1.3, palpInf: 0, bocaAb: 0.7, bocaCurva: 0, bocaLarg: 0.7, pupila: 0.7, cabeca: -2, dentes: 0 },
  sorriso: { sobY: 4, sobAng: 2, sobDentro: 0, palp: 0.8, palpInf: 0.35, bocaAb: 0.3, bocaCurva: 0.9, bocaLarg: 1.25, pupila: 1, cabeca: -1, dentes: 1 },
  triste: { sobY: 4, sobAng: -12, sobDentro: 10, palp: 0.7, palpInf: 0.2, bocaAb: 0.05, bocaCurva: -0.6, bocaLarg: 0.9, pupila: 1.05, cabeca: 5, dentes: 0 },
  cansado: { sobY: -2, sobAng: -6, sobDentro: 2, palp: 0.45, palpInf: 0.3, bocaAb: 0.1, bocaCurva: -0.25, bocaLarg: 1, pupila: 1, cabeca: 6, dentes: 0 },
  determinado: { sobY: -8, sobAng: 4, sobDentro: -8, palp: 0.8, palpInf: 0.3, bocaAb: 0, bocaCurva: 0.1, bocaLarg: 1.05, pupila: 0.9, cabeca: -2, dentes: 0 },
  grito: { sobY: 10, sobAng: -4, sobDentro: 8, palp: 1.1, palpInf: 0, bocaAb: 1, bocaCurva: -0.3, bocaLarg: 1.0, pupila: 0.6, cabeca: -6, dentes: 1 },
  fechado: { sobY: 0, sobAng: -2, sobDentro: 2, palp: 0, palpInf: 0, bocaAb: 0, bocaCurva: -0.1, bocaLarg: 1, pupila: 1, cabeca: 3, dentes: 0 },
};

const PELES = ["#F2D2B6", "#E3B48E", "#C98E63", "#9A6440", "#6E452B", "#F7DCC8"];
const CABELOS = ["#2A1D16", "#4A3324", "#7A5233", "#C79A55", "#1A1A22", "#8A8A92"];
const esc = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (v: number) => Math.max(0, Math.min(255, Math.round(v * (1 - k))));
  return `#${((1 << 24) | (f((n >> 16) & 255) << 16) | (f((n >> 8) & 255) << 8) | f(n & 255)).toString(16).slice(1)}`;
};
const mix = (a: P, b: P, k: number): P => Object.fromEntries(Object.keys(a).map((key) => [key, a[key as keyof P] + (b[key as keyof P] - a[key as keyof P]) * k])) as P;

export const Rosto: React.FC<PropsRosto> = ({
  expressao = "neutro", para, quando = 0, duracaoReacao = 14, falando = false, olhando = [0, 0], luz = "esquerda",
  pele, cabeloCor, cabelo = "curto", barba = "nenhuma", chapeu = "nenhum", oculos = false, idade = 0.3, mulher = false, seed = 1,
  suor = false, sangue = false, tapaOlho = false,
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const r = (k: string) => random(`rosto${seed}${k}`);
  const corPele = pele ?? PELES[Math.floor(r("p") * PELES.length)];
  const corCab = cabeloCor ?? CABELOS[Math.floor(r("c") * CABELOS.length)];
  const sombra = esc(corPele, 0.28), sombra2 = esc(corPele, 0.45);
  const luzEsq = luz === "esquerda";
  const id = `r${seed}${luz}`;

  // expressão atual (com reação suave)
  const kr = para ? interpolate(f, [quando, quando + duracaoReacao], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  const E0 = EXPR[expressao] ?? EXPR.neutro, E1 = (para && EXPR[para]) || E0;
  const e0 = para ? mix(E0, E1, kr * kr * (3 - 2 * kr)) : E0;
  const e: P = { ...e0, sobY: e0.sobY * 1.5, sobDentro: e0.sobDentro * 1.4, sobAng: e0.sobAng * 1.3, palp: Math.min(1.35, e0.palp * 1.12), palpInf: e0.palpInf * 0.7, bocaAb: Math.min(1, e0.bocaAb * 1.25) };

  // vida: respiração, micro-movimento da cabeça, piscada, olhar que vagueia
  const resp = Math.sin(f / 22) * 3;
  const cab = e.cabeca + Math.sin(f / 37 + seed) * 1.2;
  const pisca = (f + seed * 17) % Math.round(fps * 4.2) < 4 ? 0 : 1;
  const palp = Math.min(e.palp, pisca ? e.palp : 0.05);
  const ox = olhando[0] * 10 + Math.sin(f / 50 + seed) * 1.5, oy = olhando[1] * 6;
  const boca = falando ? e.bocaAb * 0.4 + 0.25 + 0.25 * Math.abs(Math.sin(f / 2.3)) : e.bocaAb;

  const W = 600, H = 720, cx = 300, cy = 330;
  const larg = 190 + r("l") * 20, alt = 250 + r("a") * 20;
  const topo = cy - alt + 10, linha = cy - 150 + r("h") * 20; // topo da cabeça e linha do cabelo
  const queixo = mulher ? 0.92 : 1.05;
  const olhoY = cy - 10, olhoDx = 70, olhoW = 34 + r("o") * 6, olhoH = 20 * palp;
  const sob = (lado: 1 | -1) => {
    const x0 = cx + lado * (olhoDx - 42), x1 = cx + lado * (olhoDx + 42);
    const yIn = olhoY - 46 - e.sobY - e.sobDentro * 0.8, yOut = olhoY - 46 - e.sobY - e.sobAng;
    const yMid = olhoY - 54 - e.sobY;
    return `M${x0} ${yIn} Q${cx + lado * olhoDx} ${yMid} ${x1} ${yOut}`;
  };
  const bocaY = cy + 108, bocaW = 46 * e.bocaLarg, cur = e.bocaCurva * 16;
  const abert = 6 + boca * 44;

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ overflow: "visible" }}>
      <defs>
        <linearGradient id={`${id}-pele`} x1={luzEsq ? "0.1" : "0.9"} y1="0" x2={luzEsq ? "0.9" : "0.1"} y2="0.55">
          <stop offset="0" stopColor={esc(corPele, -0.06)} />
          <stop offset="0.42" stopColor={corPele} />
          <stop offset="0.5" stopColor={sombra} />
          <stop offset="0.78" stopColor={sombra} />
          <stop offset="0.86" stopColor={sombra2} />
          <stop offset="1" stopColor={sombra2} />
        </linearGradient>
        <linearGradient id={`${id}-cab`} x1={luzEsq ? "0" : "1"} y1="0" x2={luzEsq ? "1" : "0"} y2="0">
          <stop offset="0" stopColor={esc(corCab, -0.15)} />
          <stop offset="0.5" stopColor={corCab} />
          <stop offset="0.5" stopColor={esc(corCab, 0.3)} />
          <stop offset="1" stopColor={esc(corCab, 0.45)} />
        </linearGradient>
        <radialGradient id={`${id}-iris`}>
          <stop offset="0" stopColor="#6B4A2A" />
          <stop offset="0.7" stopColor="#3A2A18" />
          <stop offset="1" stopColor="#1A1208" />
        </radialGradient>
        <clipPath id={`${id}-olhoE`}>
          <ellipse cx={cx - olhoDx} cy={olhoY} rx={olhoW} ry={Math.max(0.5, olhoH)} />
        </clipPath>
        <clipPath id={`${id}-olhoD`}>
          <ellipse cx={cx + olhoDx} cy={olhoY} rx={olhoW} ry={Math.max(0.5, tapaOlho ? 0.5 : olhoH)} />
        </clipPath>
        <clipPath id={`${id}-boca`}>
          <path d={`M${cx - bocaW} ${bocaY - cur} Q${cx} ${bocaY - cur * 0.4 - abert * 0.35} ${cx + bocaW} ${bocaY - cur} Q${cx} ${bocaY + abert + cur * 0.3} ${cx - bocaW} ${bocaY - cur} Z`} />
        </clipPath>
      </defs>
      <g transform={`translate(0 ${resp}) rotate(${cab} ${cx} ${cy + 60})`}>
        {/* pescoço e ombros */}
        <path d={`M${cx - 70} ${cy + 180} L${cx - 62} ${cy + 290} L${cx + 62} ${cy + 290} L${cx + 70} ${cy + 180} Z`} fill={sombra} />
        <path d={`M${cx - 260} ${H + 40} Q${cx - 200} ${cy + 300} ${cx - 70} ${cy + 280} L${cx + 70} ${cy + 280} Q${cx + 200} ${cy + 300} ${cx + 260} ${H + 40} Z`} fill="#1E2240" />
        {/* cabelo de trás (longo) */}
        {cabelo === "longo" && <path d={`M${cx - larg - 14} ${cy - 40} Q${cx - larg - 34} ${cy + 230} ${cx - 90} ${cy + 262} L${cx + 90} ${cy + 262} Q${cx + larg + 34} ${cy + 230} ${cx + larg + 14} ${cy - 40} C${cx + larg + 14} ${topo - 80} ${cx - larg - 14} ${topo - 80} ${cx - larg - 14} ${cy - 40} Z`} fill={`url(#${id}-cab)`} />}
        {/* orelhas */}
        {[-1, 1].map((l) => <ellipse key={l} cx={cx + l * (larg - 6)} cy={cy + 20} rx={22} ry={34} fill={l === (luzEsq ? -1 : 1) ? corPele : sombra} />)}
        {/* rosto */}
        <path d={`M${cx - larg} ${cy - 60} Q${cx - larg - 4} ${cy + 90} ${cx - larg * 0.62} ${cy + 165 * queixo} Q${cx} ${cy + 220 * queixo} ${cx + larg * 0.62} ${cy + 165 * queixo} Q${cx + larg + 4} ${cy + 90} ${cx + larg} ${cy - 60} C${cx + larg} ${topo - 60} ${cx - larg} ${topo - 60} ${cx - larg} ${cy - 60} Z`} fill={`url(#${id}-pele)`} />
        {/* maçãs do rosto / rugas */}
        {idade > 0.4 && (
          <g stroke={sombra2} strokeWidth={3} fill="none" opacity={(idade - 0.4) * 1.4}>
            <path d={`M${cx - 60} ${cy + 60} Q${cx - 70} ${cy + 110} ${cx - 45} ${cy + 140}`} />
            <path d={`M${cx + 60} ${cy + 60} Q${cx + 70} ${cy + 110} ${cx + 45} ${cy + 140}`} />
            <path d={`M${cx - 80} ${olhoY - 95} Q${cx} ${olhoY - 110} ${cx + 80} ${olhoY - 95}`} />
            <path d={`M${cx - 60} ${olhoY - 75} Q${cx} ${olhoY - 88} ${cx + 60} ${olhoY - 75}`} />
          </g>
        )}
        {/* nariz */}
        <path d={`M${cx - 4} ${olhoY + 10} Q${cx - 26} ${cy + 60} ${cx - 30} ${cy + 66} Q${cx - 12} ${cy + 82} ${cx + 14} ${cy + 72}`} fill="none" stroke={sombra2} strokeWidth={5} strokeLinecap="round" />
        <path d={`M${cx + 2} ${olhoY + 4} Q${cx + 20} ${cy + 50} ${cx + 22} ${cy + 64}`} fill="none" stroke={luzEsq ? sombra : "transparent"} strokeWidth={4} opacity={0.6} />
        <ellipse cx={cx - 16} cy={cy + 74} rx={7} ry={4} fill={sombra2} opacity={0.8} />
        <ellipse cx={cx + 14} cy={cy + 74} rx={7} ry={4} fill={sombra2} opacity={0.5} />
        {/* olhos */}
        {[-1, 1].map((l) => {
          const ex = cx + l * olhoDx;
          const fechadoCicatriz = tapaOlho && l === -1;
          const clip = l === -1 ? `${id}-olhoE` : `${id}-olhoD`;
          return (
            <g key={l}>
              {/* sombra da órbita */}
              <ellipse cx={ex} cy={olhoY + 2} rx={olhoW + 10} ry={26} fill={sombra} opacity={0.55} />
              {fechadoCicatriz ? (
                <g>
                  <path d={`M${ex - olhoW} ${olhoY} Q${ex} ${olhoY + 14} ${ex + olhoW} ${olhoY}`} fill="none" stroke="#2A1810" strokeWidth={5} strokeLinecap="round" />
                  <path d={`M${ex - 10} ${olhoY - 70} L${ex + 6} ${olhoY + 30}`} stroke="#7A2A2A" strokeWidth={6} strokeLinecap="round" opacity={0.8} />
                </g>
              ) : (
                <g clipPath={l === -1 ? undefined : undefined}>
                  <g clipPath={`url(#${clip})`}>
                    <ellipse cx={ex} cy={olhoY} rx={olhoW} ry={22} fill="#F4EFE6" />
                    <circle cx={ex + ox} cy={olhoY + oy} r={15 * e.pupila + 3} fill={`url(#${id}-iris)`} />
                    <circle cx={ex + ox} cy={olhoY + oy} r={7 * e.pupila} fill="#0A0806" />
                    <circle cx={ex + ox + (luzEsq ? -5 : 5)} cy={olhoY + oy - 5} r={3.5} fill="#FFFFFF" />
                    {/* pálpebra inferior apertando (dor, sorriso) */}
                    <rect x={ex - olhoW - 2} y={olhoY + 22 - e.palpInf * 26} width={olhoW * 2 + 4} height={30} fill={corPele} />
                  </g>
                  {/* linha da pálpebra */}
                  <path d={`M${ex - olhoW} ${olhoY} Q${ex} ${olhoY - olhoH - 2} ${ex + olhoW} ${olhoY}`} fill="none" stroke="#2A1810" strokeWidth={4} strokeLinecap="round" />
                  {mulher && <path d={`M${ex + l * olhoW} ${olhoY - 2} l${l * 10} -8`} stroke="#2A1810" strokeWidth={4} strokeLinecap="round" />}
                </g>
              )}
              {/* sobrancelha */}
              <path d={sob(l as 1 | -1)} fill="none" stroke={esc(corCab, 0.1)} strokeWidth={mulher ? 7 : 11} strokeLinecap="round" />
            </g>
          );
        })}
        {/* óculos */}
        {oculos && (
          <g fill="none" stroke="#2A2A30" strokeWidth={5}>
            <circle cx={cx - olhoDx} cy={olhoY} r={46} />
            <circle cx={cx + olhoDx} cy={olhoY} r={46} />
            <path d={`M${cx - olhoDx + 46} ${olhoY} L${cx + olhoDx - 46} ${olhoY}`} />
          </g>
        )}
        {/* boca */}
        <g clipPath={`url(#${id}-boca)`}>
          <rect x={cx - 80} y={bocaY - 60} width={160} height={140} fill="#3A1418" />
          {e.dentes > 0.3 && <rect x={cx - bocaW + 6} y={bocaY - cur - 2} width={bocaW * 2 - 12} height={12 + 4 * e.dentes} rx={3} fill="#F2EEE4" opacity={e.dentes} />}
          <ellipse cx={cx} cy={bocaY + abert * 0.9} rx={bocaW * 0.7} ry={abert * 0.45} fill="#A8404A" />
        </g>
        <path d={`M${cx - bocaW} ${bocaY - cur} Q${cx} ${bocaY - cur * 0.4 - abert * 0.35} ${cx + bocaW} ${bocaY - cur}`} fill="none" stroke="#5A2A2A" strokeWidth={4} strokeLinecap="round" />
        <path d={`M${cx - bocaW} ${bocaY - cur} Q${cx} ${bocaY + abert + cur * 0.3} ${cx + bocaW} ${bocaY - cur}`} fill="none" stroke="#5A2A2A" strokeWidth={4} strokeLinecap="round" />
        {/* barba */}
        {barba === "costeleta" && [-1, 1].map((l) => <path key={l} d={`M${cx + l * (larg - 2)} ${cy - 50} L${cx + l * (larg - 44)} ${cy - 40} Q${cx + l * (larg - 40)} ${cy + 70} ${cx + l * (larg * 0.66)} ${cy + 150} Q${cx + l * (larg * 0.9)} ${cy + 110} ${cx + l * (larg - 2)} ${cy + 20} Z`} fill={esc(corCab, 0.1)} />)}
        {(barba === "cheia" || barba === "cavanhaque") && <path d={barba === "cheia" ? `M${cx - larg + 4} ${cy + 20} Q${cx - larg} ${cy + 170} ${cx} ${cy + 240 * queixo} Q${cx + larg} ${cy + 170} ${cx + larg - 4} ${cy + 20} Q${cx + larg * 0.7} ${cy + 130} ${cx} ${cy + 150} Q${cx - larg * 0.7} ${cy + 130} ${cx - larg + 4} ${cy + 20} Z` : `M${cx - 50} ${cy + 150} Q${cx} ${cy + 235} ${cx + 50} ${cy + 150} Q${cx} ${cy + 175} ${cx - 50} ${cy + 150} Z`} fill={esc(corCab, 0.1)} />}
        {(barba === "bigode" || barba === "cheia") && <path d={`M${cx - 58} ${bocaY - 22} Q${cx} ${bocaY - 44} ${cx + 58} ${bocaY - 22} Q${cx + 30} ${bocaY - 14} ${cx} ${bocaY - 20} Q${cx - 30} ${bocaY - 14} ${cx - 58} ${bocaY - 22} Z`} fill={esc(corCab, 0.1)} />}
        {/* cabelo da frente */}
        {cabelo !== "careca" && chapeu === "nenhum" && (
          <path
            d={
              cabelo === "repartido" ? `M${cx - larg - 4} ${cy - 70} C${cx - larg - 10} ${topo - 50} ${cx - 60} ${topo - 50} ${cx - 20} ${topo - 40} C${cx + 90} ${topo - 60} ${cx + larg + 10} ${topo - 20} ${cx + larg + 4} ${cy - 70} Q${cx + larg - 30} ${linha - 10} ${cx + 40} ${linha + 6} L${cx - 70} ${linha - 30} Q${cx - larg + 20} ${linha - 10} ${cx - larg - 4} ${cy - 70} Z`
              : cabelo === "baguncado" ? `M${cx - larg - 12} ${cy - 60} L${cx - larg - 30} ${topo + 20} L${cx - 130} ${topo - 50} L${cx - 70} ${topo - 20} L${cx - 10} ${topo - 70} L${cx + 50} ${topo - 30} L${cx + 120} ${topo - 60} L${cx + larg + 30} ${topo + 10} L${cx + larg + 12} ${cy - 60} Q${cx + larg - 20} ${linha} ${cx + 60} ${linha - 14} L${cx + 10} ${linha + 10} L${cx - 50} ${linha - 16} Q${cx - larg + 20} ${linha} ${cx - larg - 12} ${cy - 60} Z`
              : cabelo === "coque" ? `M${cx - larg - 4} ${cy - 70} C${cx - larg} ${topo - 40} ${cx + larg} ${topo - 40} ${cx + larg + 4} ${cy - 70} Q${cx} ${linha + 10} ${cx - larg - 4} ${cy - 70} Z M${cx - 56} ${topo - 20} a56 56 0 1 1 112 0 a56 56 0 1 1 -112 0`
              : cabelo === "lateral" ? `M${cx - larg - 4} ${cy - 70} C${cx - larg - 6} ${topo - 30} ${cx - 40} ${topo - 50} ${cx + 10} ${topo - 44} C${cx + 110} ${topo - 50} ${cx + larg + 8} ${topo - 10} ${cx + larg + 4} ${cy - 70} Q${cx + larg - 40} ${linha + 4} ${cx + 20} ${linha - 2} Q${cx - larg + 30} ${linha + 8} ${cx - larg - 4} ${cy - 70} Z`
              : cabelo === "longo" ? `M${cx - larg - 8} ${cy - 50} C${cx - larg - 10} ${topo - 60} ${cx + larg + 10} ${topo - 60} ${cx + larg + 8} ${cy - 50} Q${cx} ${linha + 16} ${cx - larg - 8} ${cy - 50} Z`
              : `M${cx - larg - 4} ${cy - 70} C${cx - larg - 6} ${topo - 50} ${cx + larg + 6} ${topo - 50} ${cx + larg + 4} ${cy - 70} Q${cx} ${linha + 10} ${cx - larg - 4} ${cy - 70} Z`
            }
            fill={`url(#${id}-cab)`}
          />
        )}
        {/* chapéus */}
        {chapeu === "boina" && <path d={`M${cx - larg - 16} ${linha + 10} Q${cx - 20} ${topo - 90} ${cx + larg + 40} ${linha - 30} Q${cx + larg + 10} ${linha + 10} ${cx + larg - 10} ${linha + 14} Q${cx} ${linha + 30} ${cx - larg - 16} ${linha + 10} Z`} fill="#4A3A2A" />}
        {chapeu === "fedora" && (
          <g fill="#3A3A44">
            <path d={`M${cx - larg - 70} ${linha + 6} Q${cx} ${linha + 36} ${cx + larg + 70} ${linha + 6} L${cx + larg + 60} ${linha - 10} Q${cx} ${linha + 16} ${cx - larg - 60} ${linha - 10} Z`} />
            <path d={`M${cx - larg + 10} ${linha} L${cx - larg + 24} ${topo - 90} Q${cx} ${topo - 120} ${cx + larg - 24} ${topo - 90} L${cx + larg - 10} ${linha} Z`} />
            <rect x={cx - larg + 14} y={linha - 34} width={larg * 2 - 28} height={16} fill="#1E1E26" />
          </g>
        )}
        {chapeu === "capotain" && (
          <g fill="#1E1E24">
            <path d={`M${cx - larg - 60} ${linha + 10} L${cx + larg + 60} ${linha + 10} L${cx + larg + 56} ${linha - 4} L${cx - larg - 56} ${linha - 4} Z`} />
            <path d={`M${cx - larg + 20} ${linha} L${cx - larg + 40} ${topo - 170} L${cx + larg - 40} ${topo - 170} L${cx + larg - 20} ${linha} Z`} />
            <rect x={cx - larg + 26} y={linha - 32} width={larg * 2 - 52} height={16} fill="#5A4A2A" />
          </g>
        )}
        {chapeu === "touca" && <path d={`M${cx - larg - 10} ${cy - 30} C${cx - larg - 14} ${topo - 70} ${cx + larg + 14} ${topo - 70} ${cx + larg + 10} ${cy - 30} Q${cx} ${linha + 20} ${cx - larg - 10} ${cy - 30} Z`} fill="#E8E4DA" />}
        {/* ferimento (Gage) */}
        {sangue && (
          <g>
            <path d={`M${cx - 80} ${cy - alt + 10} Q${cx - 70} ${cy - 60} ${cx - 95} ${cy + 10}`} stroke="#7A1E24" strokeWidth={9} strokeLinecap="round" fill="none" />
            <path d={`M${cx - 95} ${cy + 10} q-6 40 -2 80`} stroke="#9A2A30" strokeWidth={5} strokeLinecap="round" fill="none" />
          </g>
        )}
        {/* suor */}
        {suor && [0, 1, 2].map((i) => {
          const t = ((f + i * 23) % 70) / 70;
          return <ellipse key={i} cx={cx - larg + 30 + i * 60} cy={cy - 90 + t * 120} rx={5} ry={9} fill="#BFE4FF" opacity={0.8 - t * 0.6} />;
        })}
        {/* luz de recorte do lado iluminado */}
        <path d={`M${cx + (luzEsq ? -larg : larg)} ${cy - 60} Q${cx + (luzEsq ? -larg - 4 : larg + 4)} ${cy + 90} ${cx + (luzEsq ? -larg * 0.62 : larg * 0.62)} ${cy + 165 * queixo}`} fill="none" stroke="#FFE9C8" strokeWidth={4} opacity={0.45} strokeLinecap="round" />
      </g>
    </svg>
  );
};
