interface UaDataNavigator {
  userAgentData?: { platform?: string };
}

export type HostOs = 'linux' | 'windows' | 'mac' | 'other';

export function hostOs(): HostOs {
  const ua = navigator.userAgent;
  const hint = (navigator as UaDataNavigator).userAgentData?.platform || ua;
  if (/android|cros/i.test(ua)) return 'other';
  if (/windows|win32/i.test(hint)) return 'windows';
  if (/mac/i.test(hint)) return 'mac';
  if (/linux|x11/i.test(hint)) return 'linux';
  return 'other';
}

export function osLabel(os: HostOs): string {
  switch (os) {
    case 'linux':   return 'Linux';
    case 'windows': return 'Windows';
    case 'mac':     return 'macOS';
    case 'other':   return 'my computer';
  }
}
