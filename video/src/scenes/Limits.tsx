/** What the four-board rack can carry, from the README's table. Calculated numbers, and the card says so. */
import React from "react";
import { AbsoluteFill } from "remotion";

import { rise, useT } from "../kit/motion";
import { C, FONT, SAFE } from "../kit/theme";
import { Card } from "../kit/types";

const ROWS: [big: string, what: string, small: string][] = [
  ["80 kg", "in all, boards included", "PETG, rooms up to 35 °C. PLA+: 40 kg, below 28 °C"],
  ["15 kg", "per shelf, spread out", "heavy things at the bottom. PLA+: 7 kg"],
  ["2 screws", "into the wall", "from two boards up, always"],
];

export const Limits: React.FC<{ card: Card; dur: number }> = ({ card, dur }) => {
  const t = useT();
  return (
    <AbsoluteFill style={{ background: C.mist, fontFamily: FONT, color: C.ink }}>
      <div style={{ position: "absolute", left: SAFE.x, top: SAFE.top + 10, fontSize: 84, fontWeight: 900, ...rise(t, 0.1, dur + 1) }}>{card.title}</div>
      {ROWS.map(([big, what, small], i) => (
        <div key={big} style={{ position: "absolute", left: SAFE.x, right: SAFE.x, top: 250 + i * 200, height: 176, background: C.white, borderLeft: `14px solid ${C.orange}`, display: "flex", alignItems: "center", ...rise(t, 0.7 + i * 0.9, dur + 1) }}>
          <div style={{ width: 520, paddingLeft: 44, fontSize: 108, fontWeight: 900 }}>{big}</div>
          <div>
            <div style={{ fontSize: 54, fontWeight: 700 }}>{what}</div>
            <div style={{ fontSize: 38, fontWeight: 600, color: C.muted, marginTop: 4 }}>{small}</div>
          </div>
        </div>
      ))}
      <div style={{ position: "absolute", left: SAFE.x, bottom: SAFE.bottom - 20, fontSize: 42, fontWeight: 700, color: C.red, ...rise(t, 3.4, dur + 1) }}>{card.sub}</div>
    </AbsoluteFill>
  );
};
