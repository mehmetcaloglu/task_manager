import { useState, useMemo } from 'react';
import { DndContext, DragOverlay, closestCorners, KeyboardSensor, PointerSensor, useSensor, useSensors, type DragStartEvent, type DragEndEvent } from '@dnd-kit/core';
import { sortableKeyboardCoordinates } from '@dnd-kit/sortable';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../../services/api';
import type { Status } from '../../types';
import { KanbanColumn } from './KanbanColumn';
import { TaskCard } from './TaskCard';
import { useTranslation } from 'react-i18next';
import { Search, Layers, List as ListIcon } from 'lucide-react';
import { Avatar, cn } from '../ui';
import { createPortal } from 'react-dom';

export function BoardView() {
  const { t } = useTranslation();
  const queryClient = useQueryClient();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [activeId, setActiveId] = useState<string | null>(null);
  const [filterAssignee, setFilterAssignee] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState('');

  const sensors = useSensors(
    useSensor(PointerSensor, { activationConstraint: { distance: 5 } }),
    useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates })
  );

  const columns: Status[] = ['todo', 'in-progress', 'done'];
  
  const filteredTasks = useMemo(() => {
    return tasks.filter(task => {
      const matchesSearch = task.title.toLowerCase().includes(searchQuery.toLowerCase());
      const matchesAssignee = filterAssignee ? task.assigneeId === filterAssignee : true;
      return matchesSearch && matchesAssignee;
    });
  }, [tasks, searchQuery, filterAssignee]);

  const updateTaskMutation = useMutation({
    mutationFn: ({ id, status }: { id: string; status: Status }) => api.updateTask(id, { status }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tasks'] });
    },
  });

  const addTaskMutation = useMutation({
    mutationFn: ({ title, status }: { title: string; status: Status }) => 
      api.createTask({
         title, 
         status, 
         priority: 'medium', 
         assigneeId: 'u1', 
         labels: [], 
         description: '', 
         storyPoints: 0, 
         projectId: 'p1',
         subtasks: [],
         comments: [],
         activities: []
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tasks'] });
    },
  });

  const handleDragStart = (event: DragStartEvent) => {
    setActiveId(event.active.id as string);
  };

  const handleDragEnd = (event: DragEndEvent) => {
    const { active, over } = event;
    
    if (!over) return;

    const activeTask = tasks.find(t => t.id === active.id);
    const overId = over.id;

    if (!activeTask) return;

    if (columns.includes(overId as Status)) {
       if (activeTask.status !== overId) {
         updateTaskMutation.mutate({ id: activeTask.id, status: overId as Status });
       }
    } 
    else {
       const overTask = tasks.find(t => t.id === overId);
       if (overTask && activeTask.status !== overTask.status) {
          updateTaskMutation.mutate({ id: activeTask.id, status: overTask.status });
       }
    }

    setActiveId(null);
  };

  const activeTask = activeId ? tasks.find(t => t.id === activeId) : null;
  const activeUser = activeTask ? users.find(u => u.id === activeTask.assigneeId) : null;

  return (
    <div className="flex flex-col h-[calc(100vh-6rem)] gap-4">
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
         <div>
            <div className="flex items-center gap-2 text-sm text-slate-500 mb-1">
              <span>Projects</span>
              <span className="text-slate-300">/</span>
              <span className="font-medium text-slate-900 dark:text-slate-200">Backend Team</span>
              <span className="text-slate-300">/</span>
              <span>Sprint 42</span>
            </div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('activeSprint')}</h1>
         </div>

         <div className="flex items-center gap-3">
           <div className="flex -space-x-2">
             <button 
                onClick={() => setFilterAssignee(null)} 
                className={cn("relative z-10 flex h-8 w-8 items-center justify-center rounded-full border-2 border-white bg-slate-100 text-[10px] font-medium text-slate-600 hover:bg-slate-200 dark:border-slate-800 dark:bg-slate-700 dark:text-slate-300", !filterAssignee && "ring-2 ring-indigo-500")}
                title="All"
             >
               All
             </button>
             {users.map(u => (
               <button key={u.id} onClick={() => setFilterAssignee(filterAssignee === u.id ? null : u.id)} className="transition-transform hover:z-20 hover:scale-110 focus:outline-none">
                 <Avatar 
                   src={u.avatar} 
                   fallback={u.name.substring(0, 2)} 
                   className={cn("h-8 w-8 border-2 border-white dark:border-slate-800", filterAssignee === u.id && "ring-2 ring-indigo-500")} 
                 />
               </button>
             ))}
           </div>

           <div className="h-6 w-px bg-slate-200 dark:bg-slate-700 mx-1" />

           <div className="relative">
             <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
             <input 
               type="text" 
               placeholder={t('search')} 
               className="h-9 w-48 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
               value={searchQuery}
               onChange={(e) => setSearchQuery(e.target.value)}
             />
           </div>

           <div className="flex rounded-md bg-slate-100 p-1 dark:bg-slate-800">
              <button className="rounded p-1 bg-white shadow-sm dark:bg-slate-700"><Layers className="h-4 w-4 text-slate-700 dark:text-slate-200" /></button>
              <button className="rounded p-1 text-slate-500 hover:text-slate-700 dark:text-slate-400"><ListIcon className="h-4 w-4" /></button>
           </div>
         </div>
      </div>

      <DndContext 
        sensors={sensors} 
        collisionDetection={closestCorners} 
        onDragStart={handleDragStart} 
        onDragEnd={handleDragEnd}
      >
        <div className="flex-1 overflow-x-auto overflow-y-hidden">
          <div className="flex h-full gap-6 pb-2">
            {columns.map((colId) => (
              <KanbanColumn 
                key={colId} 
                id={colId} 
                title={t(colId.replace('-', '_'))} 
                tasks={filteredTasks.filter(t => t.status === colId)}
                users={users}
                onAddTask={(title, status) => addTaskMutation.mutate({ title, status })}
              />
            ))}
          </div>
        </div>

        {createPortal(
          <DragOverlay>
            {activeTask ? <TaskCard task={activeTask} userAvatar={activeUser?.avatar} /> : null}
          </DragOverlay>,
          document.body
        )}
      </DndContext>
    </div>
  );
}

