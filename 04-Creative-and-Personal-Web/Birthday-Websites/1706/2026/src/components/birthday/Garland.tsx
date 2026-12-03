import { motion } from "motion/react";

const TEXT = "HAPPY BIRTHDAY";
const COLORS = ["#ff5d8f", "#ffb86b", "#7fd1c5", "#ffd166", "#c084fc", "#ff8fab"];

export function Garland() {
  const letters = TEXT.split("");
  return (
    <div className="pointer-events-none fixed inset-x-0 top-0 z-30 flex justify-center">
      <motion.div
        initial={{ y: -200, rotate: -4 }}
        animate={{ y: 0, rotate: 0 }}
        transition={{ type: "spring", stiffness: 80, damping: 8, mass: 1.2 }}
        className="flex w-[min(96vw,900px)] items-start justify-center gap-1 px-3 pt-2"
      >
        {letters.map((ch, i) => (
          <motion.div
            key={i}
            animate={{ rotate: [-3, 3, -3] }}
            transition={{
              duration: 2.4,
              repeat: Infinity,
              ease: "easeInOut",
              delay: i * 0.05,
            }}
            style={{
              background: COLORS[i % COLORS.length],
              clipPath: "polygon(0 0, 100% 0, 50% 100%)",
            }}
            className="flex h-16 w-10 sm:h-20 sm:w-12 items-start justify-center pt-2 text-sm sm:text-base font-extrabold text-white drop-shadow"
          >
            {ch === " " ? "·" : ch}
          </motion.div>
        ))}
      </motion.div>
    </div>
  );
}
