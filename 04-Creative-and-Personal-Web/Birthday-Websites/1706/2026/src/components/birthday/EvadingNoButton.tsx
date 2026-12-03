import { motion } from "motion/react";
import { useCallback, useEffect, useState } from "react";

const BTN_W = 110;
const BTN_H = 56;
const PAD = 16;

function randomPos() {
  if (typeof window === "undefined") return { x: 0, y: 0 };
  const maxX = Math.max(PAD, window.innerWidth - BTN_W - PAD);
  const maxY = Math.max(PAD, window.innerHeight - BTN_H - PAD);
  return {
    x: Math.random() * (maxX - PAD) + PAD,
    y: Math.random() * (maxY - PAD) + PAD,
  };
}

export function EvadingNoButton({ onEvade }: { onEvade: () => void }) {
  const [teleported, setTeleported] = useState(false);
  const [pos, setPos] = useState({ x: 0, y: 0 });

  const evade = useCallback(() => {
    setPos(randomPos());
    setTeleported(true);
    onEvade();
  }, [onEvade]);

  useEffect(() => {
    const onResize = () => {
      if (teleported) setPos(randomPos());
    };
    window.addEventListener("resize", onResize);
    return () => window.removeEventListener("resize", onResize);
  }, [teleported]);

  const handlePointerDown = (e: React.PointerEvent) => {
    // For touch/pen — prevent the click before it registers
    if (e.pointerType !== "mouse") {
      e.preventDefault();
      evade();
    }
  };

  const handleMouseEnter = () => evade();

  const baseClass =
    "select-none rounded-full bg-white px-7 py-3 text-base font-bold text-pink-500 border-2 border-pink-300 shadow-md hover:shadow-lg";

  if (!teleported) {
    return (
      <button
        type="button"
        onMouseEnter={handleMouseEnter}
        onPointerDown={handlePointerDown}
        className={baseClass}
        style={{ width: BTN_W, height: BTN_H }}
      >
        No 🙅
      </button>
    );
  }

  return (
    <motion.button
      type="button"
      onMouseEnter={handleMouseEnter}
      onPointerDown={handlePointerDown}
      animate={{ left: pos.x, top: pos.y }}
      transition={{ type: "spring", stiffness: 260, damping: 18 }}
      className={`fixed z-50 ${baseClass}`}
      style={{ width: BTN_W, height: BTN_H }}
    >
      No 🙅
    </motion.button>
  );
}
