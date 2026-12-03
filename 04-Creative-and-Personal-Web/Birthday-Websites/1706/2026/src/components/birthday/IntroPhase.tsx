import { AnimatePresence, motion } from "motion/react";
import { useEffect, useState } from "react";
import { CuteCard } from "./CuteCard";
import { EvadingNoButton } from "./EvadingNoButton";

const CARDS = [
  "It's Your Special Day Yeyey! ✨",
  "I wanted to make something special for you because you are incredibly special to me! 💕",
  "Do you wanna see what I made?? 🤔",
  "Hehe, knew you'd say yes! Have a look at it, Bhondu Jiii 🥰",
];

export function IntroPhase({ onDone }: { onDone: () => void }) {
  const [step, setStep] = useState(0);
  const [noAttempts, setNoAttempts] = useState(0);

  useEffect(() => {
    if (step === 3) {
      const t = setTimeout(onDone, 2000);
      return () => clearTimeout(t);
    }
  }, [step, onDone]);

  const advance = () => setStep((s) => Math.min(s + 1, 3));

  const yesScale = 1 + Math.min(noAttempts * 0.06, 0.5);

  return (
    <div className="flex min-h-screen items-center justify-center px-4">
      <AnimatePresence mode="wait">
        <CuteCard key={step}>
          <motion.h1
            initial={{ y: 10, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.1 }}
            className="font-display text-2xl sm:text-3xl font-bold leading-snug text-pink-700"
          >
            {CARDS[step]}
          </motion.h1>

          {step < 2 && (
            <motion.button
              whileTap={{ scale: 0.92 }}
              onClick={advance}
              className="mt-8 rounded-full bg-pink-500 px-8 py-3 text-base font-bold text-white shadow-lg shadow-pink-300/60 hover:bg-pink-600"
            >
              Next 💕
            </motion.button>
          )}

          {step === 2 && (
            <div className="mt-10 flex items-center justify-center gap-6">
              <motion.button
                onClick={advance}
                whileTap={{ scale: 0.9 }}
                animate={{ scale: [yesScale, yesScale * 1.06, yesScale] }}
                transition={{
                  duration: 1.4,
                  repeat: Infinity,
                  ease: "easeInOut",
                }}
                className="rounded-full bg-pink-500 px-8 py-3 text-base font-bold text-white shadow-xl shadow-pink-400/60 hover:bg-pink-600"
              >
                Yes! 💖
              </motion.button>
              <EvadingNoButton onEvade={() => setNoAttempts((n) => n + 1)} />
            </div>
          )}

          {step === 3 && (
            <motion.div
              animate={{ scale: [1, 1.1, 1] }}
              transition={{ duration: 1.2, repeat: Infinity }}
              className="mt-6 text-5xl"
            >
              🥳
            </motion.div>
          )}
        </CuteCard>
      </AnimatePresence>
    </div>
  );
}
