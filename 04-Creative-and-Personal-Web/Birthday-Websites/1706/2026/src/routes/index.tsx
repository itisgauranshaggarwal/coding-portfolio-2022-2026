import { createFileRoute } from "@tanstack/react-router";
import { useState } from "react";
import { AmbientBackground } from "@/components/birthday/AmbientBackground";
import { DashboardPhase } from "@/components/birthday/DashboardPhase";
import { IntroPhase } from "@/components/birthday/IntroPhase";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Happy Birthday, Bhondu Ji 💖" },
      {
        name: "description",
        content:
          "A tiny interactive birthday surprise for Bhondu Ji — music, balloons, cake and a heartfelt note.",
      },
      { property: "og:title", content: "Happy Birthday, Bhondu Ji 💖" },
      {
        property: "og:description",
        content: "Open your special little surprise 🎂✨",
      },
    ],
  }),
  component: Index,
});

function Index() {
  const [phase, setPhase] = useState<"intro" | "dashboard">("intro");

  return (
    <main className="font-display relative min-h-screen overflow-x-hidden text-rose-900">
      <AmbientBackground />
      {phase === "intro" ? (
        <IntroPhase onDone={() => setPhase("dashboard")} />
      ) : (
        <DashboardPhase />
      )}
    </main>
  );
}
