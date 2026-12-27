/** The build in ten seconds: the manual's pictures one after another, then the finished rack turns the right way up. */
import React from "react";
import { AbsoluteFill, Img } from "remotion";

import { easeInOut, rise, seg, useT } from "../kit/motion";
import { C, FONT, SAFE } from "../kit/theme";
import { Card, picSrc } from "../kit/types";

const PICS: [pic: string, words: string][] = [
  ["b1", "the top board, face down"],
  ["b2", "four legs"],
  ["b4", "two screws each"],
  ["c1", "the next board"],
  ["c2", "the next legs hide the screws"],
  ["d1", "again"],
  ["d2", "again"],
  ["e1", "the last board"],
  ["e2", "the last four legs"],
];
const START = 0.8;
const EACH = 0.95;
const BOX = { right: 90, bottom: 60, width: 1130, height: 940 } as const;

export const Sequence: React.FC<{ card: Card; dur: number }> = ({ card, dur }) => {
  const t = useT();
  const n = Math.min(PICS.length, Math.max(0, Math.floor((t - START) / EACH)));
  const flip = START + PICS.length * EACH;
  const turn = easeInOut(seg(t, flip + 0.2, flip + 1.5));
  const words = n < PICS.length ? PICS[n][1] : "turn it over";
  const img: React.CSSProperties = { width: "100%", height: "100%", objectFit: "contain", objectPosition: "center bottom" };
  return (
    <AbsoluteFill style={{ background: C.white, fontFamily: FONT, color: C.ink }}>
      <div style={{ position: "absolute", ...BOX }}>
        {n < PICS.length ? (
          <Img src={picSrc(PICS[n][0])} style={img} />
        ) : (
          <Img src={picSrc("hero")} style={{ ...img, objectPosition: "center", transform: `rotate(${(1 - turn) * 180}deg)` }} />
        )}
      </div>
      <div style={{ position: "absolute", left: SAFE.x, top: 330, width: 640, borderLeft: `14px solid ${C.orange}`, paddingLeft: 36 }}>
        <div style={{ fontSize: 88, fontWeight: 900, lineHeight: 1.05, ...rise(t, 0.1, dur + 1) }}>{card.title}</div>
        <div style={{ fontSize: 40, fontWeight: 600, color: C.muted, marginTop: 20, ...rise(t, 0.4, dur + 1) }}>{card.sub}</div>
        <div style={{ fontSize: 48, fontWeight: 700, color: C.orangeInk, marginTop: 54, minHeight: 130 }}>{t > START ? words : ""}</div>
      </div>
    </AbsoluteFill>
  );
};
