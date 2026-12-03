interface ConnectionHint {
  connection?: { saveData?: boolean };
}

/** False when the visitor asked for less motion or less data: the backdrop then stays a still poster. */
export function backdropMotionAllowed(): boolean {
  if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return false;
  return !(navigator as ConnectionHint).connection?.saveData;
}
