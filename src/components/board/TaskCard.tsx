import { useSortable } from '@dnd-kit/sortable';
import { CSS } from '@dnd-kit/utilities';
import { Avatar } from '../ui';
import type { Task } from '../../types';
import { MoreHorizontal } from 'lucide-react';
import { clsx } from 'clsx';
import { useNavigate } from 'react-router-dom';

interface TaskCardProps {
  task: Task;
  userAvatar?: string;
}

export function TaskCard({ task, userAvatar }: TaskCardProps) {
  const navigate = useNavigate();
  const {
    attributes,
    listeners,
    setNodeRef,
    transform,
    transition,
    isDragging,
  } = useSortable({ id: task.id, data: { type: 'Task', task } });

  const style = {
    transform: CSS.Translate.toString(transform),
    transition,
  };

  const getPriorityColor = (p: string) => {
    switch (p) {
      case 'urgent': return 'bg-red-500';
      case 'high': return 'bg-orange-500';
      case 'medium': return 'bg-blue-500';
      case 'low': return 'bg-slate-400';
      default: return 'bg-slate-300';
    }
  };

  return (
    <div
      ref={setNodeRef}
      style={style}
      {...attributes}
      {...listeners}
      onClick={() => navigate(`?taskId=${task.id}`)}
      className={clsx(
        "group relative flex flex-col gap-3 rounded-lg border bg-white p-3 shadow-sm transition-all hover:shadow-md active:cursor-grabbing dark:bg-slate-900 dark:border-slate-800",
        isDragging ? "opacity-50 ring-2 ring-indigo-500 ring-offset-2 rotate-2 z-50" : "opacity-100",
        task.priority === 'urgent' && "border-l-4 border-l-red-500"
      )}
    >
      <div className="flex items-center justify-between">
        <span className="text-xs font-mono text-slate-500 dark:text-slate-500">#{task.id}</span>
        <div className="flex items-center gap-2">
           <div className={clsx("h-2 w-2 rounded-full", getPriorityColor(task.priority))} />
           <button className="opacity-0 group-hover:opacity-100 transition-opacity p-1 rounded hover:bg-slate-100 dark:hover:bg-slate-800">
             <MoreHorizontal className="h-4 w-4 text-slate-500" />
           </button>
        </div>
      </div>

      <h4 className="text-sm font-medium text-slate-900 line-clamp-3 dark:text-slate-200">
        {task.title}
      </h4>

      <div className="flex items-center justify-between mt-auto pt-2">
        <div className="flex flex-wrap gap-1">
          {task.labels.map(label => (
            <span key={label} className="inline-flex items-center rounded px-1.5 py-0.5 text-[10px] font-medium bg-indigo-50 text-indigo-700 dark:bg-indigo-500/10 dark:text-indigo-300">
              {label}
            </span>
          ))}
        </div>
        
        <div className="flex items-center gap-2">
          <div className="flex items-center justify-center h-5 w-5 rounded-full bg-slate-100 text-[10px] font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
            {task.storyPoints}
          </div>
          <Avatar src={userAvatar} fallback="U" className="h-6 w-6 text-[10px]" />
        </div>
      </div>
    </div>
  );
}

