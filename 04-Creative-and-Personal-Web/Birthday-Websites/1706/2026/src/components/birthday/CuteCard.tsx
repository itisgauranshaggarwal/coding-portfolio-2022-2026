import { motion } from "motion/react";
import type { ReactNode } from "react";

export function CuteCard({
  children,
  className = "",
}: {
  children: ReactNode;
  className?: string;
}) {
  return (
    <motion.div
      initial={{ y: 30, opacity: 0, scale: 0.9 }}
      animate={{ y: 0, opacity: 1, scale: 1 }}
      exit={{ y: -30, opacity: 0, scale: 0.9 }}
      transition={{ type: "spring", stiffness: 180, damping: 16 }}
      className={`relative w-[min(92vw,560px)] rounded-[2rem] bg-white/95 px-6 py-8 sm:px-10 sm:py-12 text-center backdrop-blur-sm ${className}`}
      style={{
        boxShadow:
          "0 30px 80px -20px rgba(255, 105, 170, 0.45), 0 8px 30px -10px rgba(255, 150, 200, 0.35)",
      }}
    >
      <motion.div
        animate={{ y: [0, -6, 0], rotate: [-8, 8, -8] }}
        transition={{ duration: 2.2, repeat: Infinity, ease: "easeInOut" }}
        className="absolute -top-6 left-1/2 -translate-x-1/2 text-4xl drop-shadow"
      >
        ✨
      </motion.div>
      {children}
    </motion.div>
  );
}
