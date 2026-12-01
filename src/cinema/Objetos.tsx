/**
 * Objetos para planos de detalhe (close num objeto, com luz dura e fundo escuro).
 * Desenhados em 800x600. nome: barra | picador | relogio | caixao | pombo | lampiao | cranio | carta | graveto | guardanapos
 */
import React from "react";
import { useCurrentFrame } from "remotion";

export const Objeto: React.FC<{ nome: string; p: number; cor?: string }> = ({ nome, p, cor }) => {
  const f = useCurrentFrame();
  const W = 800, H = 600, cx = 400, cy = 300;
  const osc = Math.sin(f / 30);
  const comum = { stroke: "#05081C", strokeWidth: 3, strokeLinejoin: "round" as const };
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ overflow: "visible" }}>
      <defs>
        <linearGradient id="met" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#E3E8F2" />
          <stop offset="0.45" stopColor="#9AA3B5" />
          <stop offset="0.5" stopColor="#5A6478" />
          <stop offset="1" stopColor="#2E3442" />
        </linearGradient>
        <linearGradient id="mad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#8A5A3C" />
          <stop offset="0.5" stopColor="#5A3A24" />
          <stop offset="1" stopColor="#3A2416" />
        </linearGradient>
        <radialGradient id="chama">
          <stop offset="0" stopColor="#FFF6D0" />
          <stop offset="0.4" stopColor="#FFC45A" />
          <stop offset="1" stopColor="#FF7A2A" stopOpacity="0" />
        </radialGradient>
      </defs>
      {nome === "barra" && (
        <g transform={`rotate(${-28 + osc * 1.5} ${cx} ${cy})`}>
          <rect x={cx - 330} y={cy - 16} width={620} height={32} rx={8} fill="url(#met)" {...comum} />
          <path d={`M${cx + 290} ${cy - 16} L${cx + 370} ${cy} L${cx + 290} ${cy + 16} Z`} fill="url(#met)" {...comum} />
          {/* inscrição gravada */}
          <text x={cx - 40} y={cy + 5} fontFamily="Georgia, serif" fontSize={12} fill="#2E3442" letterSpacing={2}>PHINEAS P. GAGE · CAVENDISH · 1848</text>
          {/* sangue seco na ponta */}
          <path d={`M${cx + 200} ${cy - 10} q40 0 90 8 q-40 14 -90 10 z`} fill="#6A1A22" opacity={0.75} />
          <ellipse cx={cx - 60} cy={cy + 150} rx={300} ry={18} fill="#000" opacity={0.35} />
        </g>
      )}
      {nome === "picador" && (
        <g transform={`rotate(${-18 + osc} ${cx} ${cy})`}>
          <rect x={cx - 300} y={cy - 24} width={200} height={48} rx={10} fill="url(#mad)" {...comum} />
          <rect x={cx - 100} y={cy - 8} width={420} height={16} rx={4} fill="url(#met)" {...comum} />
          <path d={`M${cx + 310} ${cy - 8} L${cx + 380} ${cy} L${cx + 310} ${cy + 8} Z`} fill="#E3E8F2" {...comum} />
          <rect x={cx - 112} y={cy - 20} width={26} height={40} rx={6} fill="#C9A24A" {...comum} />
          <ellipse cx={cx} cy={cy + 130} rx={320} ry={16} fill="#000" opacity={0.35} />
        </g>
      )}
      {nome === "relogio" && (
        <g>
          <ellipse cx={cx} cy={cy + 200} rx={200} ry={20} fill="#000" opacity={0.35} />
          <circle cx={cx} cy={cy} r={180} fill="#C9A24A" {...comum} />
          <circle cx={cx} cy={cy} r={160} fill="#F4EFE0" />
          {Array.from({ length: 12 }).map((_, i) => {
            const a = (i / 12) * Math.PI * 2;
            return <rect key={i} x={cx - 4} y={cy - 150} width={8} height={i % 3 ? 16 : 28} fill="#2A2018" transform={`rotate(${(i * 360) / 12} ${cx} ${cy})`} />;
          })}
          <path d={`M${cx} ${cy} L${cx} ${cy - 90}`} stroke="#2A2018" strokeWidth={10} strokeLinecap="round" transform={`rotate(${135 + f * 0.02} ${cx} ${cy})`} />
          <path d={`M${cx} ${cy} L${cx} ${cy - 130}`} stroke="#2A2018" strokeWidth={6} strokeLinecap="round" transform={`rotate(${180 + f * 0.25} ${cx} ${cy})`} />
          <path d={`M${cx} ${cy + 20} L${cx} ${cy - 140}`} stroke="#B23A3A" strokeWidth={3} strokeLinecap="round" transform={`rotate(${f * 6} ${cx} ${cy})`} />
          <circle cx={cx} cy={cy} r={10} fill="#2A2018" />
        </g>
      )}
      {nome === "caixao" && (
        <g transform={`translate(0 ${osc * 2})`}>
          <ellipse cx={cx} cy={cy + 170} rx={330} ry={22} fill="#000" opacity={0.4} />
          <path d={`M${cx - 330} ${cy - 40} L${cx - 200} ${cy - 120} L${cx + 240} ${cy - 120} L${cx + 330} ${cy - 60} L${cx + 300} ${cy + 120} L${cx - 300} ${cy + 120} Z`} fill="url(#mad)" {...comum} />
          <path d={`M${cx - 330} ${cy - 40} L${cx - 200} ${cy - 120} L${cx + 240} ${cy - 120} L${cx + 330} ${cy - 60} L${cx + 240} ${cy - 20} L${cx - 200} ${cy - 20} Z`} fill="#7A4E32" {...comum} />
          {[-150, 60, 230].map((x) => <circle key={x} cx={cx + x} cy={cy + 40} r={6} fill="#C9A24A" />)}
          <text x={cx - 40} y={cy + 70} fontFamily="Georgia, serif" fontSize={22} fill="#2A1A10" letterSpacing={4} opacity={0.7}>1848</text>
        </g>
      )}
      {nome === "pombo" && (
        <g transform={`translate(${cx} ${cy + 40 + Math.abs(Math.sin(f / 16)) * -5})`}>
          <ellipse cx={0} cy={170} rx={160} ry={16} fill="#000" opacity={0.35} />
          <ellipse cx={0} cy={0} rx={150} ry={95} fill="#F4F2EA" {...comum} />
          <path d={`M-130 -20 Q-240 -40 -220 40 Q-150 70 -60 40 Z`} fill="#E4E2DA" {...comum} transform={`rotate(${osc * 4} -60 20)`} />
          <circle cx={140} cy={-80} r={55} fill="#F4F2EA" {...comum} />
          <circle cx={160} cy={-90} r={8} fill="#1A1208" />
          <circle cx={163} cy={-93} r={2.5} fill="#fff" />
          <path d={`M190 -78 L240 -66 L190 -56 Z`} fill="#E0A040" {...comum} />
          <path d={`M-40 90 L-40 150 M-60 150 L-20 150 M-40 150 L-50 170 M-40 150 L-30 170`} stroke="#E0A040" strokeWidth={6} strokeLinecap="round" fill="none" />
          <path d={`M40 90 L40 150 M20 150 L60 150 M40 150 L30 170 M40 150 L50 170`} stroke="#E0A040" strokeWidth={6} strokeLinecap="round" fill="none" />
        </g>
      )}
      {nome === "lampiao" && (
        <g transform={`translate(${cx} ${cy})`}>
          <circle cx={0} cy={0} r={260 + osc * 10} fill="url(#chama)" opacity={0.35} />
          <rect x={-60} y={120} width={120} height={30} rx={6} fill="#3A2A1E" {...comum} />
          <path d={`M-50 120 L-70 -60 L70 -60 L50 120 Z`} fill="#FFE7B0" opacity={0.85} {...comum} />
          <path d={`M-70 -60 L-30 -130 L30 -130 L70 -60 Z`} fill="#3A2A1E" {...comum} />
          <path d={`M0 -130 Q-30 -170 0 -190 Q30 -170 0 -130`} fill="none" stroke="#3A2A1E" strokeWidth={10} />
          <ellipse cx={0} cy={20 + osc * 3} rx={22} ry={44 + osc * 6} fill="url(#chama)" />
        </g>
      )}
      {nome === "cranio" && (
        <g transform={`translate(${cx} ${cy}) rotate(${osc * 2})`}>
          <ellipse cx={0} cy={210} rx={200} ry={18} fill="#000" opacity={0.4} />
          <path d={`M-170 -20 Q-180 -200 0 -210 Q180 -200 170 -20 Q170 60 110 90 L110 150 L-110 150 L-110 90 Q-170 60 -170 -20 Z`} fill="#E8DFC8" {...comum} />
          <path d={`M-150 -30 Q-120 -150 0 -160`} fill="none" stroke="#C9BC9E" strokeWidth={4} />
          <ellipse cx={-70} cy={-10} rx={42} ry={48} fill="#1A1208" />
          <ellipse cx={70} cy={-10} rx={42} ry={48} fill="#1A1208" />
          <path d={`M-18 60 L0 20 L18 60 Z`} fill="#1A1208" />
          {Array.from({ length: 7 }).map((_, i) => <rect key={i} x={-70 + i * 20} y={110} width={16} height={40} rx={4} fill="#F2EADA" {...comum} />)}
          {/* o buraco da barra (Gage) */}
          <path d={`M-60 -190 Q-30 -230 20 -200 Q10 -150 -40 -140 Z`} fill="#1A1208" {...comum} />
          <path d={`M-110 90 Q-120 40 -90 10`} fill="none" stroke="#1A1208" strokeWidth={10} strokeLinecap="round" />
        </g>
      )}
      {nome === "carta" && (
        <g transform={`translate(${cx} ${cy}) rotate(${-6 + osc})`}>
          <rect x={-260} y={-180} width={520} height={360} fill="#F0E6CC" {...comum} />
          {Array.from({ length: 9 }).map((_, i) => <rect key={i} x={-220} y={-130 + i * 34} width={380 - (i % 3) * 60} height={6} rx={3} fill="#5A4A3A" opacity={0.7} />)}
          <path d={`M160 120 q30 -30 60 0`} fill="none" stroke="#5A4A3A" strokeWidth={4} />
          <circle cx={200} cy={-120} r={26} fill="#9A2A30" />
        </g>
      )}
      {nome === "graveto" && (
        <g transform={`translate(${cx} ${cy})`}>
          <ellipse cx={0} cy={0} rx={380} ry={220} fill="#4A3A2A" />
          <ellipse cx={0} cy={0} rx={360} ry={200} fill="#5A4834" />
          {/* desenho do motor na terra, aparecendo com p */}
          <g fill="none" stroke="#2A1E14" strokeWidth={7} strokeLinecap="round" strokeDasharray={1200} strokeDashoffset={1200 * (1 - Math.min(1, p * 1.4))}>
            <circle cx={0} cy={0} r={110} />
            <circle cx={0} cy={0} r={60} />
            {[0, 60, 120].map((a) => <path key={a} d="M-150 0 L150 0" transform={`rotate(${a})`} />)}
          </g>
          <path d={`M${160 + p * 20} ${-120 + p * 60} L${300} ${-200}`} stroke="#8A6A4A" strokeWidth={10} strokeLinecap="round" />
        </g>
      )}
      {nome === "guardanapos" && (
        <g transform={`translate(${cx} ${cy})`}>
          <ellipse cx={0} cy={160} rx={340} ry={22} fill="#000" opacity={0.35} />
          {Array.from({ length: 18 }).map((_, i) => <rect key={i} x={-200 + (i % 6) * 70} y={-120 + Math.floor(i / 6) * 70 - (i < Math.floor(p * 18) ? 0 : 400)} width={60} height={60} rx={6} fill={i % 2 ? "#F4F2EA" : "#E8E4DA"} {...comum} />)}
          <rect x={-70} y={120} width={30} height={10} fill="#9AA3B5" />
          <path d="M-120 60 L-120 130 M-60 60 L-60 130" stroke="url(#met)" strokeWidth={14} strokeLinecap="round" />
          <path d="M60 60 L60 130" stroke="url(#met)" strokeWidth={14} strokeLinecap="round" />
          <path d="M60 60 l-20 -40 l40 0 z" fill="#C9D0DE" />
        </g>
      )}
    </svg>
  );
};
