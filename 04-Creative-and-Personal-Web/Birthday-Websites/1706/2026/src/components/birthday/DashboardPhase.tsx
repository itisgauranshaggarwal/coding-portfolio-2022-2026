import { AnimatePresence, motion } from "motion/react";
import { useEffect, useRef, useState } from "react";
import confetti from "canvas-confetti";
import { Balloons } from "./Balloons";
import { Cake } from "./Cake";
import { Garland } from "./Garland";
import { Letter } from "./Letter";

const STEPS = [
  "🎉 Decorate",
  "🎈 Fly the Balloons",
  "🎂 Let's Cut the Cake Bhondu Ji",
  "✉️ Well, I Have a Message for You Bhondu Ji",
];

function burstConfetti() {
  const colors = ["#ff7aa8", "#ff4d94", "#ffd1e3", "#ffe4ec", "#fff5f0", "#ffb3d1"];
  const end = Date.now() + 2500;
  (function frame() {
    confetti({
      particleCount: 5,
      angle: 60,
      spread: 70,
      startVelocity: 55,
      origin: { x: 0, y: 0.7 },
      colors,
      scalar: 1.1,
    });
    confetti({
      particleCount: 5,
      angle: 120,
      spread: 70,
      startVelocity: 55,
      origin: { x: 1, y: 0.7 },
      colors,
      scalar: 1.1,
    });
    if (Date.now() < end) requestAnimationFrame(frame);
  })();
  confetti({
    particleCount: 160,
    spread: 110,
    origin: { y: 0.6 },
    colors,
    scalar: 1.2,
  });
}

export function DashboardPhase() {
  const [step, setStep] = useState(0);
  const [balloonsKey, setBalloonsKey] = useState(0);
  const firedRef = useRef(false);

  const advance = () => {
    if (step === 1) setBalloonsKey((k) => k + 1);
    setStep((s) => Math.min(s + 1, 4));
  };

  const showGarland = step >= 1;
  const showBalloons = step >= 2;
  const showCake = step >= 3;
  const showLetter = step >= 4;

  useEffect(() => {
    if (showCake && !firedRef.current) {
      firedRef.current = true;
      burstConfetti();
    }
  }, [showCake]);

  useEffect(() => {
    if (showLetter) {
      burstConfetti();
      const id = setInterval(burstConfetti, 3500);
      return () => clearInterval(id);
    }
  }, [showLetter]);

  return (
    <div className="relative min-h-screen px-4 pb-24 pt-28 sm:pt-32">
      {showGarland && <Garland />}
      {showBalloons && <Balloons key={balloonsKey} />}

      <div className="relative z-40 flex justify-center">
        <AnimatePresence mode="wait">
          {step < 4 && (
            <motion.button
              key={step}
              initial={{ scale: 0.7, opacity: 0, y: -10 }}
              animate={{ scale: 1, opacity: 1, y: 0 }}
              exit={{ scale: 0.7, opacity: 0, y: -10 }}
              whileTap={{ scale: 0.9 }}
              whileHover={{ scale: 1.05 }}
              onClick={advance}
              transition={{ type: "spring", stiffness: 240, damping: 14 }}
              className="max-w-[92vw] rounded-full bg-pink-500 px-6 py-4 text-center text-sm sm:text-lg font-bold text-white shadow-2xl shadow-pink-400/50 hover:bg-pink-600"
            >
              {STEPS[step]}
            </motion.button>
          )}
        </AnimatePresence>
      </div>

      <div className="mt-10 flex flex-col items-center gap-6">
        {showCake && <Cake />}
        {showLetter && <Letter />}
      </div>
    </div>
  );
}
