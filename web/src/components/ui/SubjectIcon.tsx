import { Boxes, Code2, Database, Network, Sigma } from 'lucide-react';
import type { SubjectIconName } from '../../types/study';

interface SubjectIconProps {
  name: SubjectIconName;
  className?: string;
}

export function SubjectIcon({ name, className = 'h-4 w-4' }: SubjectIconProps) {
  switch (name) {
    case 'Network':
      return <Network className={className} />;
    case 'Database':
      return <Database className={className} />;
    case 'Boxes':
      return <Boxes className={className} />;
    case 'Sigma':
      return <Sigma className={className} />;
    case 'Code2':
    default:
      return <Code2 className={className} />;
  }
}
