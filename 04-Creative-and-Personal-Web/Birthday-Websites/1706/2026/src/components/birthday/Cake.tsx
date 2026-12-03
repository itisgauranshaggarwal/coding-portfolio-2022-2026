import { motion } from "motion/react";

export function Cake() {
  return (
    <motion.div
      initial={{ scale: 0, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      transition={{ type: "spring", stiffness: 200, damping: 14 }}
      className="mx-auto flex flex-col items-center"
    >
      <svg viewBox="0 0 220 200" className="w-56 sm:w-72 drop-shadow-xl">
        {/* candle */}
        <rect x="105" y="40" width="10" height="32" rx="2" fill="#fff1f4" stroke="#ec4899" strokeWidth="2" />
        {/* flame */}
        <motion.ellipse
          cx="110"
          cy="34"
          rx="6"
          ry="10"
          fill="#ffb84d"
          animate={{ ry: [10, 12, 9, 11, 10], opacity: [0.9, 1, 0.85, 1, 0.9] }}
          transition={{ duration: 0.9, repeat: Infinity, ease: "easeInOut" }}
        />
        {/* top frosting */}
        <path d="M40 90 Q110 50 180 90 L180 110 Q110 80 40 110 Z" fill="#ffd6e7" stroke="#ec4899" strokeWidth="2" />
        {/* drips */}
        <path d="M50 105 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0 q5 12 10 0" fill="#ffe4ec" stroke="#ec4899" strokeWidth="2" />
        {/* cake body */}
        <rect x="40" y="115" width="140" height="60" rx="6" fill="#fff1f4" stroke="#ec4899" strokeWidth="2" />
        {/* face */}
        <circle cx="85" cy="140" r="3" fill="#4a1d2e" />
        <circle cx="135" cy="140" r="3" fill="#4a1d2e" />
        <path d="M95 150 Q110 162 125 150" stroke="#4a1d2e" strokeWidth="2.5" fill="none" strokeLinecap="round" />
        <circle cx="70" cy="150" r="4" fill="#ffb3c6" opacity="0.7" />
        <circle cx="150" cy="150" r="4" fill="#ffb3c6" opacity="0.7" />
        {/* plate */}
        <ellipse cx="110" cy="180" rx="90" ry="6" fill="#e879a8" opacity="0.4" />
      </svg>
    </motion.div>
  );
}
