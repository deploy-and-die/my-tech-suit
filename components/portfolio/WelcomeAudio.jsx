"use client";

import { useEffect, useRef } from "react";

export function WelcomeAudio() {
  const audioRef = useRef(null);
  const hasPlayed = useRef(false);

  useEffect(() => {
    const audio = audioRef.current;

    function attemptPlayback() {
      if (!hasPlayed.current && audio.paused) {
        // Audible autoplay can be denied until a trusted interaction.
        audio.play().catch(() => {});
      }
    }

    function stopListening() {
      window.removeEventListener("click", retryOnInteraction);
      window.removeEventListener("keydown", retryOnInteraction);
    }

    function retryOnInteraction(event) {
      if (!event.isTrusted || event.defaultPrevented) return;
      if (navigator.userActivation?.isActive === false) return;
      stopListening();
      attemptPlayback();
    }

    function markPlayed() {
      hasPlayed.current = true;
      stopListening();
    }

    audio.addEventListener("playing", markPlayed);
    window.addEventListener("click", retryOnInteraction);
    window.addEventListener("keydown", retryOnInteraction);
    attemptPlayback();

    return () => {
      stopListening();
      audio.removeEventListener("playing", markPlayed);
    };
  }, []);

  return (
    <audio ref={audioRef} hidden preload="auto" src="/welcome.wav?v=3" />
  );
}
