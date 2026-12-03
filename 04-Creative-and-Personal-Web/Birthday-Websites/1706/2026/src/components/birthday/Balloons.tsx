import { motion } from "motion/react";
import { useMemo } from "react";

const COLORS = ["#ef4444", "#14b8a6", "#ec4899", "#f59e0b", "#a855f7", "#fb7185"];

export function Balloons() {
  const balloons = useMemo(
    () =>
      Array.from({ length: 50 }, (_, i) => ({
        id: i,
        left: Math.random() * 100,
        delay: Math.random() * 1.5,
        duration: 6 + Math.random() * 5,
        drift: (Math.random() - 0.5) * 120,
        color: COLORS[Math.floor(Math.random() * COLORS.length)],
        size: 32 + Math.random() * 24,
      })),
    [],
  );

  return (
    <div className="pointer-events-none fixed inset-0 z-20 overflow-hidden">
      {balloons.map((b) => (
        <motion.div
          key={b.id}
          initial={{ y: "110vh", x: 0, opacity: 0 }}
          animate={{ y: "-20vh", x: b.drift, opacity: [0, 1, 1, 0] }}
          transition={{ duration: b.duration, delay: b.delay, ease: "easeOut" }}
          style={{ position: "absolute", left: `${b.left}%` }}
        >
          <div
            style={{
              width: b.size,
              height: b.size * 1.25,
              background: `radial-gradient(circle at 30% 25%, rgba(255,255,255,0.7), ${b.color} 55%)`,
              borderRadius: "50% 50% 48% 48% / 55% 55% 45% 45%",
              boxShadow: "0 8px 16px rgba(0,0,0,0.12)",
            }}
          />
          <div
            style={{
              width: 1,
              height: 40,
              background: "rgba(0,0,0,0.25)",
              margin: "0 auto",
            }}
          />
        </motion.div>
      ))}
    </div>
  );
}
