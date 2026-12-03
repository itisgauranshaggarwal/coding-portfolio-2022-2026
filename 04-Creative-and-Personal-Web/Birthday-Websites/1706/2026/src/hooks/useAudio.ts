import { useEffect, useRef } from "react";

export function useAudio(src: string, { loop = true, volume = 0.6 } = {}) {
  const audioRef = useRef<HTMLAudioElement | null>(null);

  useEffect(() => {
    if (typeof window === "undefined") return;
    const a = new Audio(src);
    a.loop = loop;
    a.volume = volume;
    audioRef.current = a;
    return () => {
      a.pause();
      audioRef.current = null;
    };
  }, [src, loop, volume]);

  const play = async () => {
    try {
      await audioRef.current?.play();
    } catch {
      // silent fallback if file missing or autoplay blocked
    }
  };
  const pause = () => audioRef.current?.pause();
  return { play, pause };
}
