"use client";

import { useEffect, useRef } from "react";

export function WelcomeAudio() {
  const audioRef = useRef(null);
  const hasPlayed = useRef(false);

  useEffect(() => {
    const audio = audioRef.current;

    function attemptPlayback() {
      if (!hasPlayed.current && audio.paused) {
        audio.play().catch(() => {
          // The visitor can still play the greeting with the native controls.
        });
      }
    }

    function stopListening() {
      window.removeEventListener("click", retryOnInteraction);
      window.removeEventListener("keydown", retryOnInteraction);
    }

    function retryOnInteraction(event) {
      if (!event.isTrusted || event.defaultPrevented || audio.contains(event.target)) return;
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
    <figure className="hero-welcome">
      <figcaption id="welcome-caption">Welcome, stranger. Thanks for checking on me.</figcaption>
      <audio ref={audioRef} aria-labelledby="welcome-caption" controls preload="metadata">
        <source src="/welcome.wav?v=2" type="audio/wav" />
      </audio>
    </figure>
  );
}
