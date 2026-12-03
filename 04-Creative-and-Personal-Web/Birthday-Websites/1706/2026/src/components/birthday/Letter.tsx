import { motion } from "motion/react";

export function Letter() {
  return (
    <motion.div
      initial={{ opacity: 0, y: 30 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.8 }}
      className="mx-auto mt-8 w-[min(94vw,640px)] rounded-[2rem] bg-white/95 p-7 sm:p-10 text-left"
      style={{
        boxShadow: "0 30px 80px -20px rgba(255, 105, 170, 0.45)",
        backgroundImage:
          "linear-gradient(180deg, #fffaf5 0%, #fff0f6 100%)",
      }}
    >
      <h2 className="font-display text-2xl sm:text-3xl font-bold text-pink-700">
        Dear Bhondu Ji,
      </h2>
      <p className="mt-5 text-base sm:text-lg leading-relaxed text-rose-900/80">
        Happy Birthday to my favorite little chaos, Bhondu Ji! 🌸✨ Even though
        you get angry easily and we fight over the silliest things, we both know
        it&apos;s always just a temporary thing, and honestly, I hope we keep
        bickering and reuniting just like this forever. You&apos;re my truly
        irreplaceable best friend, and I want to wish you the absolute best on
        your special day. I hope this year brings you endless reasons to smile
        and that you achieve every single goal you&apos;ve set for yourself. I
        hope you receive everything you’ve been wishing for, and that your life
        stays full of happiness, laughter, and success. May you always keep that
        bright, childish spark that makes you so much fun to be around! 🧸💖🧁
      </p>
      <motion.p
        animate={{
          textShadow: [
            "0 0 6px rgba(236,72,153,0.4)",
            "0 0 18px rgba(236,72,153,0.9)",
            "0 0 6px rgba(236,72,153,0.4)",
          ],
        }}
        transition={{ duration: 2.2, repeat: Infinity, ease: "easeInOut" }}
        className="mt-6 font-display text-lg sm:text-xl font-bold text-pink-600"
      >
        Happiest Birthday Once Again! 🌸
      </motion.p>
      <p className="mt-6 text-right text-rose-700/70 italic whitespace-pre-line">
        — with love 💖{"\n"}
        Gauransh Aggarwal
      </p>
    </motion.div>
  );
}
