import { useCallback, useEffect, useState } from 'react';
import { isSubjectKey, type AppSection, type SubjectKey } from '../types/study';

export interface ParsedHashRoute {
  section: AppSection;
  subject?: SubjectKey;
  moduleKey?: string;
  targetId?: string;
}

const VALID_SECTIONS = new Set<AppSection>([
  'landing',
  'dashboard',
  'aulas',
  'questoes',
  'simulados',
  'laboratorio',
  'playground',
  'desempenho',
]);

export function parseHashRoute(rawHash: string): ParsedHashRoute {
  const clean = rawHash.replace(/^#\/?/, '').trim();
  if (!clean) {
    return { section: 'landing' };
  }

  const parts = clean.split('/').map((p) => decodeURIComponent(p)).filter(Boolean);
  if (parts.length === 0) {
    return { section: 'landing' };
  }

  // Support #/landing directly
  if (parts[0] === 'landing') {
    return { section: 'landing' };
  }

  if (isSubjectKey(parts[0])) {
    const subject = parts[0];
    const maybeSection = parts[1] as AppSection | undefined;
    const section =
      maybeSection && VALID_SECTIONS.has(maybeSection) ? maybeSection : 'dashboard';
    return {
      section,
      subject,
      moduleKey: parts[2],
      targetId: parts[3],
    };
  }

  const directSection = parts[0] as AppSection;
  if (VALID_SECTIONS.has(directSection)) {
    return { section: directSection };
  }

  return { section: 'landing' };
}

export function buildHashRoute(route: ParsedHashRoute): string {
  if (route.section === 'landing') return '#/';
  const subject = route.subject ?? 'atp';
  const segments: string[] = [subject, route.section];
  if (route.moduleKey) segments.push(encodeURIComponent(route.moduleKey));
  if (route.targetId) segments.push(encodeURIComponent(route.targetId));
  return `#/${segments.join('/')}`;
}

/**
 * Hash-based router compatible with GitHub Pages and static file hosting.
 */
export function useHashRoute() {
  const [route, setRoute] = useState<ParsedHashRoute>(() =>
    parseHashRoute(typeof window !== 'undefined' ? window.location.hash : ''),
  );

  useEffect(() => {
    const onHashChange = () => {
      setRoute(parseHashRoute(window.location.hash));
    };
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, []);

  const navigateHash = useCallback((next: ParsedHashRoute) => {
    const targetHash = buildHashRoute(next);
    setRoute(next);
    if (window.location.hash !== targetHash) {
      window.location.hash = targetHash;
    }
  }, []);

  return { route, navigateHash };
}
