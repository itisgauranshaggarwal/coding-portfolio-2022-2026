import { motion } from "motion/react";
import { useEffect, useMemo, useState } from "react";


type Floater = {
  id: number;
  left: number;
  delay: number;
  duration: number;
  size: number;
  emoji: string;
  drift: number;
};

const FLOAT_EMOJIS = ["♡", "✦", "✧", "✨", "⋆", "❀"];
const STICKER_EMOJIS = ["🧸", "🐱", "💖", "🍰", "✨", "🎀", "🌸", "🍓"];

function rand(min: number, max: number) {
  return Math.random() * (max - min) + min;
}

export function AmbientBackground() {
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);

  const floaters = useMemo<Floater[]>(
    () =>
      Array.from({ length: 38 }, (_, i) => ({
        id: i,
        left: rand(0, 100),
        delay: rand(0, 12),
        duration: rand(10, 22),
        size: rand(12, 26),
        emoji: FLOAT_EMOJIS[Math.floor(Math.random() * FLOAT_EMOJIS.length)],
        drift: rand(-40, 40),
      })),
    [],
  );

  const stickers = useMemo(
    () =>
      Array.from({ length: 10 }, (_, i) => ({
        id: i,
        emoji: STICKER_EMOJIS[i % STICKER_EMOJIS.length],
        left: rand(3, 92),
        top: rand(5, 90),
        delay: rand(0, 3),
        size: rand(22, 40),
      })),
    [],
  );

  return (
    <div
      aria-hidden
      className="pointer-events-none fixed inset-0 -z-10 overflow-hidden"
      style={{
        background:
          "linear-gradient(135deg, #fff5f0 0%, #ffe4ec 45%, #ffd1e3 100%)",
      }}
    >
      {mounted && floaters.map((f) => (
        <motion.span
          key={f.id}
          initial={{ y: "110vh", x: 0, opacity: 0 }}
          animate={{ y: "-15vh", x: f.drift, opacity: [0, 1, 1, 0] }}
          transition={{
            duration: f.duration,
            delay: f.delay,
            repeat: Infinity,
            ease: "linear",
          }}
          style={{
            position: "absolute",
            left: `${f.left}%`,
            fontSize: f.size,
            color: "#ff7aa8",
            textShadow: "0 0 6px rgba(255,150,190,0.4)",
          }}
        >
          {f.emoji}
        </motion.span>
      ))}

      {mounted && stickers.map((s) => (
        <motion.span
          key={`s-${s.id}`}
          animate={{ y: [0, -10, 0], rotate: [-5, 5, -5], scale: [1, 1.08, 1] }}
          transition={{
            duration: 4 + s.delay,
            repeat: Infinity,
            ease: "easeInOut",
            delay: s.delay,
          }}
          style={{
            position: "absolute",
            left: `${s.left}%`,
            top: `${s.top}%`,
            fontSize: s.size,
            opacity: 0.55,
          }}
        >
          {s.emoji}
        </motion.span>
      ))}
    </div>
  );
}
