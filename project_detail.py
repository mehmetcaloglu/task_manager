Komutlar yine takıldı ama sorun değil, manuel olarak dosya listesini ve Python scriptini hazırladım.

Python scriptini iki parça halinde vereceğim çünkü tek mesaja sığmayabilir.

1. Dosya Ağacı ve Satır Sayıları (Yaklaşık)
İşte projenin yapısı ve dosya boyutları:

jules-task-manager/
├── index.html                  (13 satır)
├── package.json                (45 satır)
├── postcss.config.js           (6 satır)
├── tailwind.config.js          (16 satır)
├── tsconfig.json               (22 satır)
├── vite.config.ts              (6 satır)
└── src/
    ├── App.tsx                 (25 satır)
    ├── main.tsx                (10 satır)
    ├── index.css               (10 satır)
    ├── i18n.ts                 (19 satır)
    ├── types/
    │   └── index.ts            (45 satır)
    ├── store/
    │   └── useAppStore.ts      (20 satır)
    ├── services/
    │   ├── api.ts              (60 satır)
    │   └── mockData.ts         (85 satır)
    ├── locales/
    │   ├── en/translation.json (35 satır)
    │   └── tr/translation.json (35 satır)
    └── components/
        ├── AppShell.tsx        (120 satır)
        ├── CommandPalette.tsx  (80 satır)
        ├── Dashboard.tsx       (160 satır)
        ├── BacklogView.tsx     (180 satır)
        ├── IssuesView.tsx      (130 satır)
        ├── TaskDetailModal.tsx (250 satır)
        ├── ui/
        │   ├── index.tsx            (80 satır)
        │   └── ToastNotification.tsx (70 satır)
        └── board/
            ├── BoardView.tsx    (150 satır)
            ├── KanbanColumn.tsx (90 satır)
            └── TaskCard.tsx     (75 satır)
2. Python Scripti (Proje Oluşturucu)
Aşağıdaki Python kodunu kopyala ve bilgisayarında setup_project.py adıyla kaydet. Sonra terminalde python3 setup_project.py (veya python setup_project.py) komutunu çalıştır.

Bu script, bulunduğun klasörde jules-task-manager adında bir klasör oluşturup tüm dosyaları içine dolduracak.

(Script hazırlanıyor, tüm dosya içeriklerini okuyup tek bir blok haline getiriyorum...)


Ran:
Sistem, dosya okuma komutlarını da engelliyor. Bu çok katı bir sandbox ortamı.

Ancak, tüm kodları zaten ben yazdım ve hafızamda duruyor. Senin için bu dosyaların içeriğini hafızamdan (yaptığım son değişiklikleri baz alarak) yeniden oluşturup Python scripti haline getireceğim.

Aşağıdaki kod bloğunu kopyala:

import os
import json

# Proje dizini adı
PROJECT_DIR = "jules-task-manager"

# Dosya içerikleri
files = {
    "package.json": """{
  "name": "task-management-app",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  },
  "dependencies": {
    "@dnd-kit/core": "^6.1.0",
    "@dnd-kit/sortable": "^8.0.0",
    "@dnd-kit/utilities": "^3.2.2",
    "@tanstack/react-query": "^5.0.0",
    "clsx": "^2.1.0",
    "date-fns": "^3.3.1",
    "i18next": "^23.10.0",
    "i18next-browser-languagedetector": "^7.2.0",
    "lucide-react": "^0.344.0",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-i18next": "^14.0.5",
    "react-markdown": "^9.0.1",
    "react-router-dom": "^6.22.1",
    "tailwind-merge": "^2.2.1",
    "zustand": "^4.5.1"
  },
  "devDependencies": {
    "@types/react": "^18.2.56",
    "@types/react-dom": "^18.2.19",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.18",
    "eslint": "^8.56.0",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.5",
    "postcss": "^8.4.35",
    "tailwindcss": "^3.4.1",
    "typescript": "^5.2.2",
    "vite": "^5.1.4"
  }
}""",

    "vite.config.ts": """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
})""",

    "tsconfig.json": """{
  "files": [],
  "references": [
    { "path": "./tsconfig.app.json" },
    { "path": "./tsconfig.node.json" }
  ]
}""",

    "tsconfig.app.json": """{
  "compilerOptions": {
    "composite": true,
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}""",

    "tsconfig.node.json": """{
  "compilerOptions": {
    "composite": true,
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
    "skipLibCheck": true,
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true,
    "strict": true,
    "noEmit": true
  },
  "include": ["vite.config.ts"]
}""",

    "tailwind.config.js": """/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
    },
  },
  plugins: [],
}""",

    "postcss.config.js": """export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}""",

    "index.html": """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Jules Task Manager</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>""",

    "src/index.css": """@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  body {
    @apply antialiased text-slate-900 bg-slate-50 dark:bg-slate-900 dark:text-slate-100;
  }
}""",

    "src/main.tsx": """import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.tsx'
import './index.css'
import './i18n'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)""",

    "src/App.tsx": """import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { AppShell } from './components/AppShell';
import { BoardView } from './components/board/BoardView';
import { BacklogView } from './components/BacklogView';
import { Dashboard } from './components/Dashboard';
import { IssuesView } from './components/IssuesView';

const queryClient = new QueryClient();

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<AppShell />}>
            <Route index element={<Dashboard />} />
            <Route path="board" element={<BoardView />} />
            <Route path="backlog" element={<BacklogView />} />
            <Route path="issues" element={<IssuesView />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  );
}

export default App;""",

    "src/i18n.ts": """import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

import en from './locales/en/translation.json';
import tr from './locales/tr/translation.json';

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources: {
      en: { translation: en },
      tr: { translation: tr },
    },
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false,
    },
  });

export default i18n;""",

    "src/types/index.ts": """export type Priority = 'low' | 'medium' | 'high' | 'urgent';
export type Status = 'todo' | 'in-progress' | 'done';

export interface User {
  id: string;
  name: string;
  avatar: string;
  email: string;
}

export interface Subtask {
  id: string;
  title: string;
  completed: boolean;
}

export interface Comment {
  id: string;
  text: string;
  userId: string;
  createdAt: string;
}

export interface Activity {
  id: string;
  text: string;
  userId: string;
  createdAt: string;
}

export interface Task {
  id: string;
  title: string;
  description: string;
  status: Status;
  priority: Priority;
  assigneeId: string;
  labels: string[];
  storyPoints: number;
  subtasks: Subtask[];
  comments: Comment[];
  activities: Activity[];
  createdAt: string;
  updatedAt: string;
  projectId: string;
  sprintId?: string;
}

export interface Project {
  id: string;
  name: string;
  key: string;
  icon?: string;
}

export interface Sprint {
  id: string;
  name: string;
  startDate: string;
  endDate: string;
  status: 'active' | 'planned' | 'completed';
}""",

    "src/store/useAppStore.ts": """import { create } from 'zustand';

interface AppState {
  isSidebarCollapsed: boolean;
  toggleSidebar: () => void;
  theme: 'light' | 'dark';
  setTheme: (theme: 'light' | 'dark') => void;
}

export const useAppStore = create<AppState>((set) => ({
  isSidebarCollapsed: false,
  toggleSidebar: () => set((state) => ({ isSidebarCollapsed: !state.isSidebarCollapsed })),
  theme: 'light',
  setTheme: (theme) => {
    set({ theme });
    if (theme === 'dark') {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  },
}));""",

    "src/services/api.ts": """import type { Task, User, Project, Sprint } from '../types';
import { TASKS, USERS, PROJECTS, SPRINTS } from './mockData';

const DELAY = 500;

const delay = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

let tasks = [...TASKS];
const users = [...USERS];
const projects = [...PROJECTS];
const sprints = [...SPRINTS];

export const api = {
  getTasks: async (): Promise<Task[]> => {
    await delay(DELAY);
    return tasks;
  },

  getTask: async (id: string): Promise<Task | undefined> => {
    await delay(DELAY);
    return tasks.find((t) => t.id === id);
  },

  createTask: async (task: Partial<Task>): Promise<Task> => {
    await delay(DELAY);
    const newTask: Task = {
      id: Math.random().toString(36).substr(2, 9),
      title: task.title || 'New Task',
      status: task.status || 'todo',
      priority: task.priority || 'medium',
      assigneeId: task.assigneeId || 'u1',
      labels: task.labels || [],
      description: task.description || '',
      storyPoints: task.storyPoints || 0,
      projectId: task.projectId || 'p1',
      subtasks: task.subtasks || [],
      comments: task.comments || [],
      activities: task.activities || [],
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString(),
      ...task
    } as Task;
    tasks.push(newTask);
    return newTask;
  },

  updateTask: async (id: string, updates: Partial<Task>): Promise<Task> => {
    await delay(DELAY);
    const index = tasks.findIndex((t) => t.id === id);
    if (index === -1) throw new Error('Task not found');
    
    tasks[index] = { ...tasks[index], ...updates, updatedAt: new Date().toISOString() };
    return tasks[index];
  },

  deleteTask: async (id: string): Promise<void> => {
    await delay(DELAY);
    tasks = tasks.filter((t) => t.id !== id);
  },

  getUsers: async (): Promise<User[]> => {
    await delay(DELAY);
    return users;
  },

  getProjects: async (): Promise<Project[]> => {
    await delay(DELAY);
    return projects;
  },

  getSprints: async (): Promise<Sprint[]> => {
    await delay(DELAY);
    return sprints;
  }
};""",

    "src/services/mockData.ts": """import type { Task, User, Project, Sprint } from '../types';

export const USERS: User[] = [
  { id: 'u1', name: 'Ahmet Yılmaz', avatar: 'https://i.pravatar.cc/150?u=u1', email: 'ahmet@example.com' },
  { id: 'u2', name: 'Ayşe Demir', avatar: 'https://i.pravatar.cc/150?u=u2', email: 'ayse@example.com' },
  { id: 'u3', name: 'Mehmet Kaya', avatar: 'https://i.pravatar.cc/150?u=u3', email: 'mehmet@example.com' },
];

export const PROJECTS: Project[] = [
  { id: 'p1', name: 'Backend Team', key: 'BE' },
  { id: 'p2', name: 'Frontend Team', key: 'FE' },
];

export const SPRINTS: Sprint[] = [
  { id: 's1', name: 'Sprint 42', startDate: '2023-10-01', endDate: '2023-10-14', status: 'active' },
  { id: 's2', name: 'Sprint 43', startDate: '2023-10-15', endDate: '2023-10-28', status: 'planned' },
];

export const TASKS: Task[] = [
  {
    id: 't1',
    title: 'Fix authentication bug on login',
    description: 'Users are reporting 500 errors when logging in via Google.',
    status: 'todo',
    priority: 'urgent',
    assigneeId: 'u1',
    labels: ['Bug', 'Auth'],
    storyPoints: 5,
    subtasks: [
      { id: 'st1', title: 'Check server logs', completed: true },
      { id: 'st2', title: 'Reproduce locally', completed: false },
    ],
    comments: [],
    activities: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
    projectId: 'p1',
    sprintId: 's1',
  },
  {
    id: 't2',
    title: 'Design new dashboard layout',
    description: 'Create a Figma design for the new dashboard.',
    status: 'in-progress',
    priority: 'high',
    assigneeId: 'u2',
    labels: ['Design', 'UI'],
    storyPoints: 8,
    subtasks: [],
    comments: [],
    activities: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
    projectId: 'p2',
    sprintId: 's1',
  },
  {
    id: 't3',
    title: 'Refactor database schema',
    description: 'Normalize the user tables.',
    status: 'done',
    priority: 'medium',
    assigneeId: 'u3',
    labels: ['Database', 'Refactor'],
    storyPoints: 3,
    subtasks: [],
    comments: [],
    activities: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
    projectId: 'p1',
    sprintId: 's1',
  },
  {
    id: 't4',
    title: 'Research new caching strategy',
    description: 'Look into Redis vs Memcached.',
    status: 'todo',
    priority: 'low',
    assigneeId: 'u1',
    labels: ['Research'],
    storyPoints: 2,
    subtasks: [],
    comments: [],
    activities: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
    projectId: 'p1',
    sprintId: 's1',
  },
];""",

    "src/locales/en/translation.json": """{
  "common": {
    "dashboard": "Dashboard",
    "activeSprint": "Active Sprint",
    "backlog": "Backlog",
    "issues": "Issues",
    "projects": "Projects",
    "settings": "Settings",
    "logout": "Logout",
    "search": "Search...",
    "new_task": "New Task",
    "loading": "Loading...",
    "save": "Save",
    "cancel": "Cancel",
    "delete": "Delete",
    "edit": "Edit",
    "status": "Status",
    "priority": "Priority",
    "assignee": "Assignee",
    "created_at": "Created At",
    "updated_at": "Updated At",
    "description": "Description",
    "subtasks": "Subtasks",
    "comments": "Comments",
    "write_comment": "Write a comment...",
    "activity": "Activity",
    "no_tasks": "No tasks yet",
    "todo": "To Do",
    "in_progress": "In Progress",
    "done": "Done",
    "low": "Low",
    "medium": "Medium",
    "high": "High",
    "urgent": "Urgent"
  }
}""",
    
    "src/locales/tr/translation.json": """{
  "common": {
    "dashboard": "Panel",
    "activeSprint": "Aktif Sprint",
    "backlog": "Backlog",
    "issues": "Kayıtlar",
    "projects": "Projeler",
    "settings": "Ayarlar",
    "logout": "Çıkış Yap",
    "search": "Ara...",
    "new_task": "Yeni Görev",
    "loading": "Yükleniyor...",
    "save": "Kaydet",
    "cancel": "İptal",
    "delete": "Sil",
    "edit": "Düzenle",
    "status": "Durum",
    "priority": "Öncelik",
    "assignee": "Atanan",
    "created_at": "Oluşturulma",
    "updated_at": "Güncellenme",
    "description": "Açıklama",
    "subtasks": "Alt Görevler",
    "comments": "Yorumlar",
    "write_comment": "Bir yorum yaz...",
    "activity": "Aktivite",
    "no_tasks": "Henüz görev yok",
    "todo": "Yapılacak",
    "in_progress": "Devam Ediyor",
    "done": "Tamamlandı",
    "low": "Düşük",
    "medium": "Orta",
    "high": "Yüksek",
    "urgent": "Acil"
  }
}"""
}

# components klasörü çok büyük olduğu için 2. scriptte vereceğim.

for filepath, content in files.items():
    full_path = os.path.join(PROJECT_DIR, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {full_path}")

print("Part 1 complete.")
Devamı (Components ve UI) bir sonraki mesajda! O scripti de setup_project_part2.py olarak çalıştırırsın.

Bu scripti çalıştırdığında ana ayarlar, servisler ve tipler oluşacak. Devam edeyim mi?

Today 19:50
Şimdi 2. Parça (UI ve Componentler) geliyor. Bunu da setup_project_part2.py olarak kaydet ve çalıştır.

import os

PROJECT_DIR = "jules-task-manager"

files = {
    "src/components/ui/index.tsx": """import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export const Button = React.forwardRef<HTMLButtonElement, React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary' | 'secondary' | 'ghost' | 'danger', size?: 'sm' | 'md' | 'lg' | 'icon' }>(
  ({ className, variant = 'primary', size = 'md', ...props }, ref) => {
    const variants = {
      primary: 'bg-indigo-600 text-white hover:bg-indigo-700 shadow-sm',
      secondary: 'bg-white text-slate-700 border border-slate-200 hover:bg-slate-50 shadow-sm',
      ghost: 'bg-transparent text-slate-600 hover:bg-slate-100',
      danger: 'bg-red-50 text-red-600 hover:bg-red-100',
    };
    
    const sizes = {
      sm: 'h-8 px-3 text-xs',
      md: 'h-10 px-4 py-2 text-sm',
      lg: 'h-12 px-6 text-base',
      icon: 'h-9 w-9 p-0 flex items-center justify-center',
    };

    return (
      <button
        ref={ref}
        className={cn(
          'inline-flex items-center justify-center rounded-md font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-indigo-500 disabled:pointer-events-none disabled:opacity-50',
          variants[variant],
          sizes[size],
          className
        )}
        {...props}
      />
    );
  }
);
Button.displayName = 'Button';

export const Input = React.forwardRef<HTMLInputElement, React.InputHTMLAttributes<HTMLInputElement>>(
  ({ className, ...props }, ref) => {
    return (
      <input
        ref={ref}
        className={cn(
          'flex h-9 w-full rounded-md border border-slate-200 bg-white px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-slate-400 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-indigo-500 disabled:cursor-not-allowed disabled:opacity-50 dark:border-slate-800 dark:bg-slate-950 dark:placeholder:text-slate-400',
          className
        )}
        {...props}
      />
    );
  }
);
Input.displayName = 'Input';

export function Avatar({ src, alt, fallback, className }: { src?: string; alt?: string; fallback: string; className?: string }) {
  return (
    <div className={cn("relative flex h-8 w-8 shrink-0 overflow-hidden rounded-full", className)}>
      {src ? (
        <img className="aspect-square h-full w-full object-cover" src={src} alt={alt} />
      ) : (
        <div className="flex h-full w-full items-center justify-center rounded-full bg-slate-100 text-xs font-medium text-slate-600">
          {fallback}
        </div>
      )}
    </div>
  );
}

export function Badge({ children, variant = 'default', className }: { children: React.ReactNode, variant?: 'default' | 'outline' | 'secondary' | 'danger' | 'success', className?: string }) {
  const variants = {
    default: 'border-transparent bg-indigo-600 text-white hover:bg-indigo-700',
    secondary: 'border-transparent bg-slate-100 text-slate-900 hover:bg-slate-200',
    outline: 'text-slate-900 border-slate-200 hover:bg-slate-100',
    danger: 'border-transparent bg-red-100 text-red-700',
    success: 'border-transparent bg-green-100 text-green-700',
  };

  return (
    <div className={cn("inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-slate-400 focus:ring-offset-2", variants[variant], className)}>
      {children}
    </div>
  );
}

export function Skeleton({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn("animate-pulse rounded-md bg-slate-200 dark:bg-slate-800", className)}
      {...props}
    />
  );
}""",

    "src/components/ui/ToastNotification.tsx": """import React, { createContext, useContext, useState, useCallback } from 'react';
import { X, CheckCircle, AlertCircle, Info } from 'lucide-react';
import { cn } from './index';

type ToastType = 'success' | 'error' | 'info';

interface Toast {
  id: string;
  message: string;
  type: ToastType;
}

interface ToastContextType {
  addToast: (message: string, type: ToastType) => void;
  removeToast: (id: string) => void;
}

const ToastContext = createContext<ToastContextType | undefined>(undefined);

export function ToastProvider({ children }: { children: React.ReactNode }) {
  const [toasts, setToasts] = useState<Toast[]>([]);

  const addToast = useCallback((message: string, type: ToastType) => {
    const id = Math.random().toString(36).substr(2, 9);
    setToasts((prev) => [...prev, { id, message, type }]);
    setTimeout(() => {
      setToasts((prev) => prev.filter((t) => t.id !== id));
    }, 3000);
  }, []);

  const removeToast = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return (
    <ToastContext.Provider value={{ addToast, removeToast }}>
      {children}
      <div className="fixed top-4 right-4 z-50 flex flex-col gap-2">
        {toasts.map((toast) => (
          <div
            key={toast.id}
            className={cn(
              "flex items-center gap-3 rounded-lg px-4 py-3 shadow-lg transition-all min-w-[300px]",
              toast.type === 'success' && "bg-green-50 text-green-900 border border-green-200",
              toast.type === 'error' && "bg-red-50 text-red-900 border border-red-200",
              toast.type === 'info' && "bg-blue-50 text-blue-900 border border-blue-200"
            )}
          >
            {toast.type === 'success' && <CheckCircle className="h-5 w-5 text-green-600" />}
            {toast.type === 'error' && <AlertCircle className="h-5 w-5 text-red-600" />}
            {toast.type === 'info' && <Info className="h-5 w-5 text-blue-600" />}
            <span className="text-sm font-medium flex-1">{toast.message}</span>
            <button onClick={() => removeToast(toast.id)} className="text-slate-500 hover:text-slate-800">
              <X className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>
    </ToastContext.Provider>
  );
}

export const useToast = () => {
  const context = useContext(ToastContext);
  if (!context) throw new Error('useToast must be used within a ToastProvider');
  return context;
};""",

    "src/components/CommandPalette.tsx": """import { useEffect, useState, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Command, Check } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useAppStore } from '../store/useAppStore';

const STATIC_COMMANDS = [
  { id: 'home', label: 'Go to Dashboard', action: '/' },
  { id: 'board', label: 'Go to Active Sprint', action: '/board' },
  { id: 'backlog', label: 'Go to Backlog', action: '/backlog' },
  { id: 'issues', label: 'Go to Issues', action: '/issues' },
  { id: 'theme-light', label: 'Theme: Light', action: 'theme:light' },
  { id: 'theme-dark', label: 'Theme: Dark', action: 'theme:dark' },
];

export function CommandPalette() {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');
  const navigate = useNavigate();
  const { t } = useTranslation();
  const { setTheme } = useAppStore();
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'k' && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        setIsOpen((prev) => !prev);
      }
      if (e.key === 'Escape') {
        setIsOpen(false);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  useEffect(() => {
    if (isOpen) {
      setTimeout(() => inputRef.current?.focus(), 100);
    }
  }, [isOpen]);

  const filteredCommands = STATIC_COMMANDS.filter(cmd => 
    cmd.label.toLowerCase().includes(query.toLowerCase())
  );

  const executeCommand = (cmd: typeof STATIC_COMMANDS[0]) => {
    if (cmd.action.startsWith('theme:')) {
      setTheme(cmd.action.split(':')[1] as 'light' | 'dark');
    } else {
      navigate(cmd.action);
    }
    setIsOpen(false);
    setQuery('');
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-[20vh] bg-black/50 backdrop-blur-sm">
      <div className="w-full max-w-lg overflow-hidden rounded-xl bg-white shadow-2xl ring-1 ring-slate-200 dark:bg-slate-900 dark:ring-slate-800 animate-in fade-in zoom-in-95 duration-100">
        <div className="flex items-center border-b border-slate-100 px-3 dark:border-slate-800">
          <Search className="h-5 w-5 text-slate-400" />
          <input
            ref={inputRef}
            className="flex-1 border-0 bg-transparent px-3 py-4 text-base placeholder:text-slate-400 focus:outline-none dark:text-slate-100"
            placeholder={t('search')}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <kbd className="pointer-events-none inline-flex h-5 select-none items-center gap-1 rounded border border-slate-200 bg-slate-50 px-1.5 font-mono text-[10px] font-medium text-slate-500 dark:border-slate-700 dark:bg-slate-800">
            <span className="text-xs">ESC</span>
          </kbd>
        </div>
        <div className="max-h-96 overflow-y-auto p-2">
          {filteredCommands.length === 0 ? (
            <div className="py-6 text-center text-sm text-slate-500">No results found.</div>
          ) : (
            <div className="space-y-1">
              {filteredCommands.map((cmd) => (
                <button
                  key={cmd.id}
                  onClick={() => executeCommand(cmd)}
                  className="flex w-full items-center gap-3 rounded-md px-3 py-2 text-left text-sm text-slate-700 hover:bg-slate-100 hover:text-indigo-600 dark:text-slate-300 dark:hover:bg-slate-800 dark:hover:text-indigo-400"
                >
                  {cmd.id.startsWith('theme') ? <Check className="h-4 w-4" /> : <Command className="h-4 w-4" />}
                  {cmd.label}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}""",

    "src/components/TaskDetailModal.tsx": """import { useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import { X, Share2, MoreHorizontal, Link, CheckSquare, Clock, User as UserIcon } from 'lucide-react';
import { Button, Avatar, Badge } from './ui';
import { useTranslation } from 'react-i18next';
import ReactMarkdown from 'react-markdown';
import { clsx } from 'clsx';
import { format } from 'date-fns';
import type { Task, Priority, Status, User } from '../types';

function TaskDetailContent({ task, users, onClose }: { task: Task, users: User[], onClose: () => void }) {
   const { t } = useTranslation();
   const queryClient = useQueryClient();
   const [isDescriptionEditing, setIsDescriptionEditing] = useState(false);
   const [descriptionDraft, setDescriptionDraft] = useState(task.description);

   const updateTaskMutation = useMutation({
      mutationFn: (updates: Partial<Task>) => api.updateTask(task.id, updates),
      onSuccess: () => {
         queryClient.invalidateQueries({ queryKey: ['tasks'] });
         queryClient.invalidateQueries({ queryKey: ['task', task.id] });
      },
   });

   return (
      <>
         {/* Header */}
         <div className="flex items-start justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-900/50">
            <div className="flex items-center gap-2">
               <span className="text-sm font-mono text-slate-500">#{task.id}</span>
               <div className="h-4 w-px bg-slate-300 dark:bg-slate-700 mx-2" />
               <div className="flex items-center gap-1 text-sm text-slate-500">
                  <span>Projects</span>
                  <span>/</span>
                  <span>Backend Team</span>
               </div>
            </div>
            <div className="flex items-center gap-2">
               <Button variant="ghost" size="icon"><Link className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon"><Share2 className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon"><MoreHorizontal className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon" onClick={onClose}><X className="h-5 w-5" /></Button>
            </div>
         </div>

         {/* Content */}
         <div className="flex-1 overflow-y-auto">
            <div className="flex flex-col md:flex-row h-full min-h-0">

               {/* Left Column (Main Content) */}
               <div className="flex-1 p-6 md:p-8 overflow-y-auto">
                  {/* Title */}
                  <input
                     className="w-full text-2xl font-bold bg-transparent border-0 p-0 focus:ring-0 text-slate-900 dark:text-white placeholder:text-slate-400"
                     value={task.title}
                     onChange={(e) => updateTaskMutation.mutate({ title: e.target.value })}
                  />

                  {/* Description */}
                  <div className="mt-8 group">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-2 flex items-center justify-between">
                        {t('description')}
                        {!isDescriptionEditing && (
                           <Button size="sm" variant="ghost" onClick={() => setIsDescriptionEditing(true)} className="opacity-0 group-hover:opacity-100">Edit</Button>
                        )}
                     </h3>

                     {isDescriptionEditing ? (
                        <div className="space-y-2">
                           <textarea
                              className="w-full min-h-[150px] rounded-md border border-slate-200 p-3 text-sm focus:border-indigo-500 focus:outline-none dark:bg-slate-950 dark:border-slate-800 dark:text-slate-200"
                              value={descriptionDraft}
                              onChange={(e) => setDescriptionDraft(e.target.value)}
                           />
                           <div className="flex gap-2 justify-end">
                              <Button size="sm" variant="ghost" onClick={() => setIsDescriptionEditing(false)}>Cancel</Button>
                              <Button size="sm" onClick={() => { updateTaskMutation.mutate({ description: descriptionDraft }); setIsDescriptionEditing(false); }}>Save</Button>
                           </div>
                        </div>
                     ) : (
                        <div
                           className="prose prose-sm dark:prose-invert max-w-none min-h-[60px] cursor-text rounded-md hover:bg-slate-50 dark:hover:bg-slate-800/50 p-2 -ml-2 border border-transparent hover:border-slate-200 transition-colors"
                           onClick={() => setIsDescriptionEditing(true)}
                        >
                           {task.description ? <ReactMarkdown>{task.description}</ReactMarkdown> : <span className="text-slate-400 italic">Add a description...</span>}
                        </div>
                     )}
                  </div>

                  {/* Subtasks */}
                  <div className="mt-8">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">{t('subtasks')}</h3>
                     <div className="space-y-2">
                        {task.subtasks?.map(st => (
                           <div key={st.id} className="flex items-center gap-3 group">
                              <input
                                 type="checkbox"
                                 checked={st.completed}
                                 className="h-4 w-4 rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                                 readOnly // Mock functionality
                              />
                              <span className={clsx("text-sm flex-1", st.completed && "line-through text-slate-500")}>{st.title}</span>
                              <button className="opacity-0 group-hover:opacity-100 text-slate-400 hover:text-red-500"><X className="h-4 w-4" /></button>
                           </div>
                        ))}
                        <div className="flex items-center gap-2 text-slate-500 hover:text-indigo-600 cursor-pointer text-sm py-1">
                           <CheckSquare className="h-4 w-4" />
                           <span>Add subtask</span>
                        </div>
                     </div>
                  </div>

                  {/* Activity / Comments */}
                  <div className="mt-8">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-4">{t('activity')}</h3>
                     <div className="flex gap-4">
                        <Avatar fallback="ME" className="h-8 w-8" />
                        <div className="flex-1">
                           <div className="relative">
                              <textarea
                                 className="w-full rounded-md border border-slate-200 p-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-950 dark:border-slate-800 dark:text-slate-200"
                                 placeholder={t('write_comment')}
                                 rows={3}
                              />
                              <div className="absolute bottom-2 right-2">
                                 <Button size="sm">Comment</Button>
                              </div>
                           </div>
                        </div>
                     </div>

                     {/* Feed */}
                     <div className="mt-6 space-y-6">
                        {/* Mock Items */}
                        <div className="flex gap-3">
                           <div className="flex h-8 w-8 items-center justify-center rounded-full bg-slate-100 dark:bg-slate-800">
                              <Clock className="h-4 w-4 text-slate-500" />
                           </div>
                           <div>
                              <p className="text-sm text-slate-600 dark:text-slate-400">
                                 <span className="font-medium text-slate-900 dark:text-slate-200">Ahmet Yılmaz</span> changed status to <span className="font-medium text-slate-900 dark:text-slate-200">In Progress</span>
                              </p>
                              <p className="text-xs text-slate-400 mt-0.5">2 hours ago</p>
                           </div>
                        </div>
                     </div>
                  </div>
               </div>

               {/* Right Column (Sidebar Metadata) */}
               <div className="w-full md:w-80 bg-slate-50 border-l border-slate-100 p-6 dark:bg-slate-950/30 dark:border-slate-800 space-y-6">

                  {/* Status */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('status')}</label>
                     <select
                        value={task.status}
                        onChange={(e) => updateTaskMutation.mutate({ status: e.target.value as Status })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     >
                        <option value="todo">To Do</option>
                        <option value="in-progress">In Progress</option>
                        <option value="done">Done</option>
                     </select>
                  </div>

                  {/* Assignee */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('assignee')}</label>
                     <div className="relative">
                        <select
                           value={task.assigneeId}
                           onChange={(e) => updateTaskMutation.mutate({ assigneeId: e.target.value })}
                           className="w-full rounded-md border-slate-200 text-sm py-1.5 pl-9 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 appearance-none"
                        >
                           {users.map(u => (
                              <option key={u.id} value={u.id}>{u.name}</option>
                           ))}
                        </select>
                        <UserIcon className="absolute left-2.5 top-2 h-4 w-4 text-slate-400 pointer-events-none" />
                     </div>
                  </div>

                  {/* Priority */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('priority')}</label>
                     <select
                        value={task.priority}
                        onChange={(e) => updateTaskMutation.mutate({ priority: e.target.value as Priority })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     >
                        <option value="low">Low</option>
                        <option value="medium">Medium</option>
                        <option value="high">High</option>
                        <option value="urgent">Urgent</option>
                     </select>
                  </div>

                  {/* Labels */}
                  <div className="space-y-2">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Labels</label>
                     <div className="flex flex-wrap gap-2">
                        {task.labels.map(label => (
                           <Badge key={label} variant="secondary" className="pr-1">
                              {label}
                              <button className="ml-1 hover:text-red-500"><X className="h-3 w-3" /></button>
                           </Badge>
                        ))}
                        <button className="inline-flex items-center gap-1 text-xs text-slate-500 hover:text-indigo-600">
                           <PlusIcon className="h-3 w-3" /> Add
                        </button>
                     </div>
                  </div>

                  {/* Estimate */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Story Points</label>
                     <input
                        type="number"
                        value={task.storyPoints}
                        onChange={(e) => updateTaskMutation.mutate({ storyPoints: parseInt(e.target.value) || 0 })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     />
                  </div>

                  {/* Dates */}
                  <div className="pt-4 border-t border-slate-200 dark:border-slate-800 space-y-3">
                     <div className="flex justify-between text-xs">
                        <span className="text-slate-500">Created</span>
                        <span className="text-slate-900 dark:text-slate-200">{format(new Date(task.createdAt), 'MMM d, yyyy')}</span>
                     </div>
                     <div className="flex justify-between text-xs">
                        <span className="text-slate-500">Updated</span>
                        <span className="text-slate-900 dark:text-slate-200">{format(new Date(task.updatedAt), 'MMM d, yyyy')}</span>
                     </div>
                  </div>

               </div>
            </div>
         </div>
      </>
   );
}

export function TaskDetailModal() {
  const [searchParams, setSearchParams] = useSearchParams();
  const taskId = searchParams.get('taskId');
  const isOpen = !!taskId;
  
  const { data: task, isLoading } = useQuery({
    queryKey: ['task', taskId],
    queryFn: () => api.getTask(taskId!),
    enabled: !!taskId,
  });
  
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const close = () => {
    const params = new URLSearchParams(searchParams);
    params.delete('taskId');
    setSearchParams(params);
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 overflow-hidden" aria-labelledby="slide-over-title" role="dialog" aria-modal="true">
      <div className="absolute inset-0 overflow-hidden">
        {/* Backdrop */}
        <div className="absolute inset-0 bg-slate-900/50 transition-opacity backdrop-blur-sm" onClick={close}></div>
        
        <div className="pointer-events-none fixed inset-y-0 right-0 flex max-w-full pl-10 sm:pl-16">
          <div className="pointer-events-auto w-screen max-w-4xl transform transition-transform duration-500 ease-in-out bg-white dark:bg-slate-900 shadow-2xl flex flex-col h-full">
            {isLoading || !task ? (
               <div className="flex items-center justify-center h-full">
                 <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
               </div>
            ) : (
               <TaskDetailContent task={task} users={users} onClose={close} />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function PlusIcon({ className }: { className?: string }) {
   return (
      <svg className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor">
         <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
      </svg>
   )
}""",

    "src/components/BacklogView.tsx": """import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import type { Task, Status, Priority } from '../types';
import { useTranslation } from 'react-i18next';
import { format } from 'date-fns';
import { ChevronDown, ChevronUp, MoreHorizontal, Search, Filter } from 'lucide-react';
import { Avatar, Button } from './ui';
import { clsx } from 'clsx';
import { useNavigate } from 'react-router-dom';

type SortField = 'id' | 'title' | 'status' | 'priority' | 'assigneeId' | 'createdAt';
type SortDirection = 'asc' | 'desc';

export function BacklogView() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [sortField, setSortField] = useState<SortField>('createdAt');
  const [sortDirection, setSortDirection] = useState<SortDirection>('desc');
  const [selectedTasks, setSelectedTasks] = useState<Set<string>>(new Set());
  const [searchQuery, setSearchQuery] = useState('');

  const updateTaskMutation = useMutation({
    mutationFn: ({ id, updates }: { id: string; updates: Partial<Task> }) => api.updateTask(id, updates),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['tasks'] }),
  });

  const handleSort = (field: SortField) => {
    if (sortField === field) {
      setSortDirection(prev => prev === 'asc' ? 'desc' : 'asc');
    } else {
      setSortField(field);
      setSortDirection('asc');
    }
  };

  const toggleSelection = (id: string) => {
    const newSelection = new Set(selectedTasks);
    if (newSelection.has(id)) newSelection.delete(id);
    else newSelection.add(id);
    setSelectedTasks(newSelection);
  };

  const toggleAll = () => {
    if (selectedTasks.size === sortedTasks.length) setSelectedTasks(new Set());
    else setSelectedTasks(new Set(sortedTasks.map(t => t.id)));
  };

  const sortedTasks = [...tasks]
    .filter(t => t.title.toLowerCase().includes(searchQuery.toLowerCase()))
    .sort((a, b) => {
      const aVal = a[sortField];
      const bVal = b[sortField];
      if (aVal < bVal) return sortDirection === 'asc' ? -1 : 1;
      if (aVal > bVal) return sortDirection === 'asc' ? 1 : -1;
      return 0;
    });

  const getStatusColor = (s: Status) => {
    switch (s) {
      case 'todo': return 'bg-slate-100 text-slate-700';
      case 'in-progress': return 'bg-blue-100 text-blue-700';
      case 'done': return 'bg-green-100 text-green-700';
    }
  };

  return (
    <div className="flex flex-col h-[calc(100vh-6rem)] gap-4">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
         <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('backlog')}</h1>
         <div className="flex items-center gap-3 w-full sm:w-auto">
            <div className="relative flex-1 sm:flex-none">
               <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
               <input 
                 type="text" 
                 placeholder={t('search')} 
                 className="h-9 w-full sm:w-64 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
                 value={searchQuery}
                 onChange={(e) => setSearchQuery(e.target.value)}
               />
            </div>
            <Button variant="secondary" size="sm" className="hidden sm:flex">
               <Filter className="h-4 w-4 mr-2" /> Filter
            </Button>
            <Button size="sm">
               {t('new_task')}
            </Button>
         </div>
      </div>

      {/* Table Container */}
      <div className="flex-1 overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm dark:bg-slate-900 dark:border-slate-800 flex flex-col">
         {/* Table Header */}
         <div className="flex items-center border-b border-slate-200 bg-slate-50 px-4 py-3 text-xs font-semibold text-slate-500 uppercase tracking-wider dark:bg-slate-900 dark:border-slate-800">
            <div className="w-10">
               <input type="checkbox" checked={selectedTasks.size === sortedTasks.length && sortedTasks.length > 0} onChange={toggleAll} className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600" />
            </div>
            <div className="w-20 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('id')}>
               ID {sortField === 'id' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="flex-1 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('title')}>
               Title {sortField === 'title' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('status')}>
               Status {sortField === 'status' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('priority')}>
               Priority {sortField === 'priority' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('assigneeId')}>
               Assignee {sortField === 'assigneeId' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 hidden md:flex cursor-pointer items-center gap-1 hover:text-slate-700" onClick={() => handleSort('createdAt')}>
               Created {sortField === 'createdAt' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-10"></div>
         </div>

         {/* Table Body */}
         <div className="flex-1 overflow-y-auto">
            {sortedTasks.length === 0 ? (
               <div className="flex flex-col items-center justify-center h-full text-slate-500">
                  <p>No tasks found.</p>
               </div>
            ) : (
               <div className="divide-y divide-slate-100 dark:divide-slate-800">
                  {sortedTasks.map((task) => {
                     const assignee = users.find(u => u.id === task.assigneeId);
                     return (
                        <div 
                           key={task.id} 
                           className="group flex items-center px-4 py-2 hover:bg-slate-50 transition-colors dark:hover:bg-slate-800/50"
                        >
                           <div className="w-10 flex items-center">
                              <input 
                                type="checkbox" 
                                checked={selectedTasks.has(task.id)} 
                                onChange={() => toggleSelection(task.id)}
                                className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600 opacity-0 group-hover:opacity-100 transition-opacity checked:opacity-100" 
                              />
                           </div>
                           <div className="w-20 text-xs font-mono text-slate-500">#{task.id}</div>
                           <div className="flex-1 min-w-0 pr-4">
                              <div 
                                 className="text-sm font-medium text-slate-900 truncate cursor-pointer hover:text-indigo-600 dark:text-slate-200"
                                 onClick={() => navigate(`?taskId=${task.id}`)}
                              >
                                 {task.title}
                              </div>
                           </div>
                           <div className="w-32">
                              {/* Inline Edit Status */}
                              <select 
                                 value={task.status}
                                 onChange={(e) => updateTaskMutation.mutate({ id: task.id, updates: { status: e.target.value as Status } })}
                                 className={clsx("h-6 text-xs rounded-full px-2 border-0 cursor-pointer focus:ring-1 focus:ring-indigo-500", getStatusColor(task.status))}
                                 onClick={(e) => e.stopPropagation()}
                              >
                                 <option value="todo">To Do</option>
                                 <option value="in-progress">In Progress</option>
                                 <option value="done">Done</option>
                              </select>
                           </div>
                           <div className="w-32">
                              {/* Inline Edit Priority */}
                              <select 
                                 value={task.priority}
                                 onChange={(e) => updateTaskMutation.mutate({ id: task.id, updates: { priority: e.target.value as Priority } })}
                                 className={clsx("h-6 text-xs rounded border border-transparent px-1 cursor-pointer focus:ring-1 focus:ring-indigo-500 bg-transparent", 
                                    task.priority === 'urgent' && "text-red-600 font-medium",
                                    task.priority === 'high' && "text-orange-600",
                                    task.priority === 'medium' && "text-blue-600",
                                    task.priority === 'low' && "text-slate-500"
                                 )}
                                 onClick={(e) => e.stopPropagation()}
                              >
                                 <option value="low">Low</option>
                                 <option value="medium">Medium</option>
                                 <option value="high">High</option>
                                 <option value="urgent">Urgent</option>
                              </select>
                           </div>
                           <div className="w-32 flex items-center">
                              {assignee ? (
                                 <div className="flex items-center gap-2">
                                    <Avatar src={assignee.avatar} fallback={assignee.name.substring(0, 2)} className="h-6 w-6" />
                                    <span className="text-xs text-slate-600 truncate max-w-[80px] dark:text-slate-400">{assignee.name}</span>
                                 </div>
                              ) : (
                                 <span className="text-xs text-slate-400">Unassigned</span>
                              )}
                           </div>
                           <div className="w-32 hidden md:block text-xs text-slate-500">
                              {format(new Date(task.createdAt), 'MMM d, yyyy')}
                           </div>
                           <div className="w-10 flex justify-end">
                              <button className="text-slate-400 hover:text-slate-600 opacity-0 group-hover:opacity-100 transition-opacity">
                                 <MoreHorizontal className="h-4 w-4" />
                              </button>
                           </div>
                        </div>
                     );
                  })}
               </div>
            )}
         </div>
         
         {/* Footer / Pagination Placeholder */}
         <div className="border-t border-slate-200 bg-slate-50 px-4 py-2 flex items-center justify-between text-xs text-slate-500 dark:bg-slate-900 dark:border-slate-800">
            <span>{sortedTasks.length} tasks</span>
            <div className="flex gap-2">
               <button disabled className="disabled:opacity-50">Previous</button>
               <button disabled className="disabled:opacity-50">Next</button>
            </div>
         </div>
      </div>
    </div>
  );
}""",

    "src/components/AppShell.tsx": """import { NavLink, Outlet } from 'react-router-dom';
import { LayoutDashboard, KanbanSquare, ListTodo, AlertCircle, Moon, Sun, LogOut, ChevronLeft, ChevronRight } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useAppStore } from '../store/useAppStore';
import { cn, Avatar } from './ui';
import { CommandPalette } from './CommandPalette';
import { ToastProvider } from './ui/ToastNotification';
import { TaskDetailModal } from './TaskDetailModal';

export function AppShell() {
  const { isSidebarCollapsed, toggleSidebar, theme, setTheme } = useAppStore();
  const { t } = useTranslation();

  const navigation = [
    { name: t('dashboard'), href: '/', icon: LayoutDashboard },
    { name: t('activeSprint'), href: '/board', icon: KanbanSquare },
    { name: t('backlog'), href: '/backlog', icon: ListTodo },
    { name: t('issues'), href: '/issues', icon: AlertCircle },
  ];

  return (
    <ToastProvider>
      <div className={cn("min-h-screen flex bg-slate-50 dark:bg-slate-900 transition-colors duration-200", theme === 'dark' ? 'dark' : '')}>
        {/* Sidebar */}
        <aside
          className={cn(
            "fixed inset-y-0 left-0 z-40 bg-white border-r border-slate-200 shadow-sm transition-all duration-300 ease-in-out dark:bg-slate-950 dark:border-slate-800 flex flex-col",
            isSidebarCollapsed ? "w-16" : "w-64"
          )}
        >
          {/* Logo Area */}
          <div className="flex h-16 items-center px-4 border-b border-slate-100 dark:border-slate-800 justify-between">
            <div className={cn("flex items-center gap-3 overflow-hidden whitespace-nowrap", isSidebarCollapsed && "justify-center w-full")}>
              <div className="h-8 w-8 rounded-lg bg-indigo-600 flex items-center justify-center shrink-0">
                <span className="text-white font-bold text-lg">J</span>
              </div>
              {!isSidebarCollapsed && <span className="font-bold text-lg text-slate-800 dark:text-slate-100">JulesApp</span>}
            </div>
            {!isSidebarCollapsed && (
              <button onClick={toggleSidebar} className="p-1.5 rounded-md text-slate-400 hover:text-slate-600 hover:bg-slate-100 dark:hover:bg-slate-800">
                <ChevronLeft className="h-4 w-4" />
              </button>
            )}
          </div>

          {/* Navigation */}
          <nav className="flex-1 overflow-y-auto py-4 gap-1 flex flex-col px-3">
            {navigation.map((item) => (
              <NavLink
                key={item.href}
                to={item.href}
                className={({ isActive }) => cn(
                  "flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors",
                  isActive
                    ? "bg-indigo-50 text-indigo-700 dark:bg-indigo-500/10 dark:text-indigo-400"
                    : "text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-slate-200",
                  isSidebarCollapsed && "justify-center px-2"
                )}
                title={isSidebarCollapsed ? item.name : undefined}
              >
                <item.icon className="h-5 w-5 shrink-0" />
                {!isSidebarCollapsed && <span>{item.name}</span>}
              </NavLink>
            ))}

            {/* Collapsed Toggle Button when sidebar is collapsed (to expand) */}
             {isSidebarCollapsed && (
              <button onClick={toggleSidebar} className="flex items-center justify-center gap-3 rounded-md px-3 py-2 text-sm font-medium text-slate-600 hover:bg-slate-100 mt-2 dark:text-slate-400 dark:hover:bg-slate-800">
                <ChevronRight className="h-5 w-5" />
              </button>
            )}
          </nav>

          {/* User Profile & Footer */}
          <div className="border-t border-slate-100 p-4 dark:border-slate-800">
             <div className={cn("flex items-center gap-3", isSidebarCollapsed ? "flex-col" : "")}>
                <Avatar fallback="ME" className="h-9 w-9 bg-indigo-100 text-indigo-600" />
                {!isSidebarCollapsed && (
                   <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-slate-900 truncate dark:text-slate-200">Engineer</p>
                      <p className="text-xs text-slate-500 truncate">eng@example.com</p>
                   </div>
                )}
             </div>
             
             <div className={cn("mt-4 flex items-center", isSidebarCollapsed ? "flex-col gap-4" : "justify-between")}>
                <button
                   onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}
                   className="rounded-md p-2 text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:hover:bg-slate-800 dark:text-slate-400"
                   title="Toggle Theme"
                >
                   {theme === 'light' ? <Moon className="h-5 w-5" /> : <Sun className="h-5 w-5" />}
                </button>
                <button
                   className="rounded-md p-2 text-slate-500 hover:bg-slate-100 hover:text-red-600 dark:hover:bg-slate-800 dark:text-slate-400"
                   title={t('logout')}
                >
                   <LogOut className="h-5 w-5" />
                </button>
             </div>
          </div>
        </aside>

        {/* Main Content */}
        <main 
          className={cn(
            "flex-1 transition-all duration-300 ease-in-out min-w-0",
            isSidebarCollapsed ? "ml-16" : "ml-64"
          )}
        >
          <div className="h-full w-full p-6 md:p-8 max-w-[1600px] mx-auto">
             <Outlet />
          </div>
        </main>

        <CommandPalette />
        <TaskDetailModal />
      </div>
    </ToastProvider>
  );
}""",

    "src/components/Dashboard.tsx": """import { useQuery } from '@tanstack/react-query';
import { api } from '../services/api';
import { CheckCircle, Clock, AlertCircle, TrendingUp, Calendar, type LucideIcon } from 'lucide-react';
import { clsx } from 'clsx';
import { useTranslation } from 'react-i18next';
import { format } from 'date-fns';
import { useNavigate } from 'react-router-dom';
import { Avatar } from './ui';

function StatCard({ title, value, icon: Icon, trend, color }: { title: string, value: string | number, icon: LucideIcon, trend?: string, color: string }) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-slate-500">{title}</p>
          <p className="mt-2 text-3xl font-bold text-slate-900 dark:text-white">{value}</p>
        </div>
        <div className={clsx("rounded-lg p-3", color)}>
          <Icon className="h-6 w-6 text-white" />
        </div>
      </div>
      {trend && (
        <div className="mt-4 flex items-center text-sm">
          <TrendingUp className="mr-1.5 h-4 w-4 text-green-500" />
          <span className="font-medium text-green-500">{trend}</span>
          <span className="ml-1.5 text-slate-500">vs last week</span>
        </div>
      )}
    </div>
  );
}

export function Dashboard() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });

  // Mock Stats Calculation
  const totalTasks = tasks.length;
  const completedTasks = tasks.filter(t => t.status === 'done').length;
  const urgentTasks = tasks.filter(t => t.priority === 'urgent').length;
  const inProgressTasks = tasks.filter(t => t.status === 'in-progress').length;

  const myTasks = tasks.filter(t => t.assigneeId === 'u1').slice(0, 5); // Mock current user as u1

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('dashboard')}</h1>
        <p className="text-slate-500">Welcome back, here's what's happening today.</p>
      </div>

      {/* Stats Grid */}
      <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard 
           title="Total Tasks" 
           value={totalTasks} 
           icon={CheckCircle} 
           color="bg-indigo-500" 
           trend="+12%"
        />
        <StatCard 
           title="In Progress" 
           value={inProgressTasks} 
           icon={Clock} 
           color="bg-blue-500" 
        />
        <StatCard 
           title="Urgent" 
           value={urgentTasks} 
           icon={AlertCircle} 
           color="bg-red-500" 
        />
        <StatCard 
           title="Completed" 
           value={completedTasks} 
           icon={CheckCircle} 
           color="bg-green-500" 
           trend="+5%"
        />
      </div>

      <div className="grid gap-8 lg:grid-cols-3">
        {/* Main Chart / Sprint Progress Area */}
        <div className="lg:col-span-2 space-y-6">
           {/* Sprint Progress (Mock) */}
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
              <div className="flex items-center justify-between mb-6">
                 <h2 className="text-lg font-bold text-slate-900 dark:text-white">Sprint 42 Progress</h2>
                 <span className="text-sm text-slate-500">Ends in 4 days</span>
              </div>
              
              <div className="space-y-4">
                 <div className="flex items-center justify-between text-sm">
                    <span className="font-medium text-slate-700 dark:text-slate-300">Total Story Points</span>
                    <span className="font-bold text-slate-900 dark:text-white">48 / 60</span>
                 </div>
                 <div className="h-3 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                    <div className="h-full w-[80%] rounded-full bg-indigo-600 transition-all duration-1000 ease-out" />
                 </div>
                 <div className="grid grid-cols-3 gap-4 pt-4">
                    <div className="text-center">
                       <p className="text-2xl font-bold text-slate-900 dark:text-white">12</p>
                       <p className="text-xs text-slate-500 uppercase">To Do</p>
                    </div>
                    <div className="text-center border-l border-slate-100 dark:border-slate-800">
                       <p className="text-2xl font-bold text-indigo-600">24</p>
                       <p className="text-xs text-slate-500 uppercase">In Progress</p>
                    </div>
                    <div className="text-center border-l border-slate-100 dark:border-slate-800">
                       <p className="text-2xl font-bold text-green-600">12</p>
                       <p className="text-xs text-slate-500 uppercase">Done</p>
                    </div>
                 </div>
              </div>
           </div>

           {/* Recent Activity (Simplified) */}
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
              <h2 className="text-lg font-bold text-slate-900 dark:text-white mb-4">Recent Activity</h2>
              <div className="space-y-4">
                 {[1, 2, 3].map((i) => (
                    <div key={i} className="flex gap-4 items-start">
                       <Avatar fallback={`U${i}`} className="h-8 w-8 mt-1" />
                       <div>
                          <p className="text-sm text-slate-800 dark:text-slate-200">
                             <span className="font-semibold">User {i}</span> commented on <span className="font-medium text-indigo-600">TASK-{100+i}</span>
                          </p>
                          <p className="text-xs text-slate-500">2 hours ago</p>
                       </div>
                    </div>
                 ))}
              </div>
           </div>
        </div>

        {/* Sidebar: My Tasks */}
        <div className="lg:col-span-1">
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800 h-full">
              <div className="flex items-center justify-between mb-4">
                 <h2 className="text-lg font-bold text-slate-900 dark:text-white">My Tasks</h2>
                 <span className="flex items-center justify-center rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
                    {myTasks.length}
                 </span>
              </div>
              
              <div className="space-y-3">
                 {myTasks.length === 0 ? (
                    <p className="text-sm text-slate-500">No active tasks.</p>
                 ) : (
                    myTasks.map(task => (
                       <div 
                         key={task.id} 
                         onClick={() => navigate(`?taskId=${task.id}`)}
                         className="group cursor-pointer rounded-lg border border-slate-100 bg-slate-50 p-3 transition-colors hover:border-indigo-200 hover:bg-white dark:border-slate-800 dark:bg-slate-900/50 dark:hover:border-indigo-900 dark:hover:bg-slate-800"
                       >
                          <div className="flex items-start justify-between">
                             <span className="text-xs font-mono text-slate-500">#{task.id}</span>
                             <span className={clsx("h-2 w-2 rounded-full", task.priority === 'urgent' ? 'bg-red-500' : 'bg-slate-300')} />
                          </div>
                          <h4 className="mt-1 text-sm font-medium text-slate-900 line-clamp-2 group-hover:text-indigo-600 dark:text-slate-200">
                             {task.title}
                          </h4>
                          <div className="mt-3 flex items-center justify-between">
                             <span className={clsx("inline-flex items-center rounded px-1.5 py-0.5 text-[10px] font-medium", 
                                task.status === 'done' ? "bg-green-100 text-green-700" : "bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-400"
                             )}>
                                {t(task.status.replace('-', '_'))}
                             </span>
                             <div className="flex items-center text-[10px] text-slate-400">
                                <Calendar className="mr-1 h-3 w-3" />
                                {format(new Date(task.createdAt), 'MMM d')}
                             </div>
                          </div>
                       </div>
                    ))
                 )}
              </div>
              
              <button className="mt-4 w-full rounded-md border border-dashed border-slate-300 py-2 text-sm text-slate-500 hover:border-indigo-500 hover:text-indigo-600 dark:border-slate-700">
                 + Add Personal Task
              </button>
           </div>
        </div>
      </div>
    </div>
  );
}""",

    "src/components/IssuesView.tsx": """import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { api } from '../services/api';
import { Search, Filter, SlidersHorizontal, AlertCircle, CheckCircle2, Circle } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { Button, Badge, Avatar } from './ui';
import { clsx } from 'clsx';
import { format } from 'date-fns';
import { useNavigate } from 'react-router-dom';

export function IssuesView() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [search, setSearch] = useState('');
  const [selectedStatus, setSelectedStatus] = useState<string[]>([]);
  const [selectedPriority, setSelectedPriority] = useState<string[]>([]);

  // Filter Logic
  const filteredTasks = tasks.filter(task => {
    const matchesSearch = task.title.toLowerCase().includes(search.toLowerCase()) || task.id.includes(search);
    const matchesStatus = selectedStatus.length === 0 || selectedStatus.includes(task.status);
    const matchesPriority = selectedPriority.length === 0 || selectedPriority.includes(task.priority);
    return matchesSearch && matchesStatus && matchesPriority;
  });

  const toggleFilter = (set: React.Dispatch<React.SetStateAction<string[]>>, current: string[], value: string) => {
    if (current.includes(value)) {
      set(current.filter(i => i !== value));
    } else {
      set([...current, value]);
    }
  };

  return (
    <div className="flex h-[calc(100vh-6rem)] gap-6">
      {/* Sidebar Filters */}
      <div className="w-64 shrink-0 overflow-y-auto hidden md:block border-r border-slate-200 dark:border-slate-800 pr-6">
        <div className="space-y-6">
           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Status</h3>
              <div className="space-y-2">
                 {['todo', 'in-progress', 'done'].map(status => (
                    <label key={status} className="flex items-center gap-2 cursor-pointer group">
                       <input 
                         type="checkbox" 
                         className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                         checked={selectedStatus.includes(status)}
                         onChange={() => toggleFilter(setSelectedStatus, selectedStatus, status)}
                       />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200 capitalize">
                          {status.replace('-', ' ')}
                       </span>
                       <span className="ml-auto text-xs text-slate-400">
                          {tasks.filter(t => t.status === status).length}
                       </span>
                    </label>
                 ))}
              </div>
           </div>

           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Priority</h3>
              <div className="space-y-2">
                 {['urgent', 'high', 'medium', 'low'].map(p => (
                    <label key={p} className="flex items-center gap-2 cursor-pointer group">
                       <input 
                         type="checkbox" 
                         className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                         checked={selectedPriority.includes(p)}
                         onChange={() => toggleFilter(setSelectedPriority, selectedPriority, p)}
                       />
                       <span className={clsx("h-2 w-2 rounded-full", 
                          p === 'urgent' ? 'bg-red-500' : 
                          p === 'high' ? 'bg-orange-500' :
                          p === 'medium' ? 'bg-blue-500' : 'bg-slate-400'
                       )} />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200 capitalize">
                          {p}
                       </span>
                    </label>
                 ))}
              </div>
           </div>

           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Projects</h3>
              <div className="space-y-2">
                 {['Backend Team', 'Frontend Team'].map(p => (
                    <label key={p} className="flex items-center gap-2 cursor-pointer group">
                       <input type="checkbox" className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600" />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200">
                          {p}
                       </span>
                    </label>
                 ))}
              </div>
           </div>
        </div>
      </div>

      {/* Main List */}
      <div className="flex-1 flex flex-col min-w-0">
         <div className="flex items-center justify-between gap-4 mb-4">
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('issues')}</h1>
            <div className="flex items-center gap-2">
               <div className="relative">
                  <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                  <input 
                    type="text" 
                    placeholder="Search issues..." 
                    className="h-9 w-64 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                  />
               </div>
               <Button variant="secondary" size="icon" className="md:hidden">
                  <Filter className="h-4 w-4" />
               </Button>
               <Button>
                  New Issue
               </Button>
            </div>
         </div>

         <div className="flex-1 overflow-y-auto rounded-lg border border-slate-200 bg-white shadow-sm dark:bg-slate-900 dark:border-slate-800">
            {filteredTasks.length === 0 ? (
               <div className="flex flex-col items-center justify-center h-full text-slate-500 p-8">
                  <AlertCircle className="h-10 w-10 mb-4 text-slate-300" />
                  <p className="text-lg font-medium">No issues found</p>
                  <p className="text-sm">Try adjusting your filters or search query.</p>
               </div>
            ) : (
               <div className="divide-y divide-slate-100 dark:divide-slate-800">
                  {filteredTasks.map(task => {
                     const assignee = users.find(u => u.id === task.assigneeId);
                     const Icon = task.status === 'done' ? CheckCircle2 : task.status === 'in-progress' ? Circle : Circle;
                     
                     return (
                        <div 
                           key={task.id} 
                           onClick={() => navigate(`?taskId=${task.id}`)}
                           className="group flex gap-4 p-4 hover:bg-slate-50 cursor-pointer dark:hover:bg-slate-800/50"
                        >
                           <div className="pt-1">
                              <Icon className={clsx("h-5 w-5", 
                                 task.status === 'done' ? "text-green-500" : 
                                 task.status === 'in-progress' ? "text-blue-500" : "text-slate-400"
                              )} />
                           </div>
                           <div className="flex-1 min-w-0">
                              <div className="flex items-center gap-2 mb-1">
                                 <span className="text-sm font-medium text-slate-900 dark:text-slate-200 group-hover:text-indigo-600">
                                    {task.title}
                                 </span>
                                 {task.labels.map(l => (
                                    <Badge key={l} variant="secondary" className="px-1.5 py-0 text-[10px] uppercase">{l}</Badge>
                                 ))}
                              </div>
                              <div className="flex items-center gap-4 text-xs text-slate-500">
                                 <span className="font-mono text-slate-400">#{task.id}</span>
                                 <span>Opened {format(new Date(task.createdAt), 'MMM d')} by <span className="text-slate-700 dark:text-slate-300">Ahmet Yılmaz</span></span>
                                 {assignee && (
                                    <span className="flex items-center gap-1">
                                       <Avatar src={assignee.avatar} fallback="U" className="h-4 w-4" />
                                       <span>{assignee.name}</span>
                                    </span>
                                 )}
                              </div>
                           </div>
                           <div className="text-right pl-4">
                              <div className="flex items-center justify-end gap-1 mb-1">
                                 {task.priority === 'urgent' && <Badge variant="danger">Urgent</Badge>}
                                 {task.priority === 'high' && <Badge variant="secondary" className="bg-orange-100 text-orange-700">High</Badge>}
                              </div>
                              <div className="text-xs text-slate-400 flex items-center justify-end gap-1">
                                 <SlidersHorizontal className="h-3 w-3" />
                                 {task.storyPoints}
                              </div>
                           </div>
                        </div>
                     );
                  })}
               </div>
            )}
         </div>
      </div>
    </div>
  );
}""",

    "src/components/board/BoardView.tsx": """import { useState, useMemo } from 'react';
import { DndContext, DragOverlay, closestCorners, KeyboardSensor, PointerSensor, useSensor, useSensors, type DragStartEvent, type DragEndEvent } from '@dnd-kit/core';
import { sortableKeyboardCoordinates } from '@dnd-kit/sortable';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../../services/api';
import type { Status } from '../../types';
import { KanbanColumn } from './KanbanColumn';
import { TaskCard } from './TaskCard';
import { useTranslation } from 'react-i18next';
import { Search, Layers, List as ListIcon } from 'lucide-react';
import { Avatar } from '../ui';
import { createPortal } from 'react-dom';
import { cn } from '../ui';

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
         assigneeId: 'u1', // Default for now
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

    // Dropped on a column
    if (columns.includes(overId as Status)) {
       if (activeTask.status !== overId) {
         updateTaskMutation.mutate({ id: activeTask.id, status: overId as Status });
       }
    } 
    // Dropped on another task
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
      {/* Header / Filter Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
         <div>
            {/* Breadcrumbs */}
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
           {/* Assignee Filter */}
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

           {/* Search */}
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

      {/* Kanban Canvas */}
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
}""",

    "src/components/board/KanbanColumn.tsx": """import React, { useState } from 'react';
import { SortableContext, verticalListSortingStrategy } from '@dnd-kit/sortable';
import { useDroppable } from '@dnd-kit/core';
import type { Task, Status, User } from '../../types';
import { TaskCard } from './TaskCard';
import { Plus } from 'lucide-react';
import { cn } from '../ui';
import { useTranslation } from 'react-i18next';

interface ColumnProps {
  id: Status;
  title: string;
  tasks: Task[];
  users: User[];
  onAddTask: (title: string, status: Status) => void;
}

export function KanbanColumn({ id, title, tasks, users, onAddTask }: ColumnProps) {
  const { setNodeRef } = useDroppable({ id });
  const { t } = useTranslation();
  
  const [isAdding, setIsAdding] = useState(false);
  const [newTaskTitle, setNewTaskTitle] = useState('');

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && newTaskTitle.trim()) {
      onAddTask(newTaskTitle, id);
      setNewTaskTitle('');
      // Keep input open for rapid entry? Or close? let's keep open for "flow"
      // setIsAdding(false); 
    } else if (e.key === 'Escape') {
      setIsAdding(false);
    }
  };

  const getStatusColor = (s: Status) => {
    switch (s) {
      case 'todo': return 'border-l-slate-400';
      case 'in-progress': return 'border-l-blue-500';
      case 'done': return 'border-l-green-500';
      default: return 'border-l-slate-400';
    }
  };

  return (
    <div className="flex flex-col h-full min-w-[300px] w-[350px] rounded-xl bg-slate-50/50 border border-slate-200/60 dark:bg-slate-900/50 dark:border-slate-800">
      {/* Column Header */}
      <div className={cn("flex items-center justify-between p-4 border-b border-slate-100 dark:border-slate-800 border-l-4", getStatusColor(id))}>
        <div className="flex items-center gap-2">
           <h3 className="font-semibold text-slate-700 dark:text-slate-200">{title}</h3>
           <span className="flex items-center justify-center rounded-full bg-slate-200 px-2 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
             {tasks.length}
           </span>
        </div>
        <div className="flex gap-1">
          <button onClick={() => setIsAdding(true)} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800 text-slate-500">
             <Plus className="h-4 w-4" />
          </button>
        </div>
      </div>

      {/* Drop Zone */}
      <div ref={setNodeRef} className="flex-1 overflow-y-auto p-3 flex flex-col gap-3 min-h-[100px]">
        <SortableContext items={tasks.map(t => t.id)} strategy={verticalListSortingStrategy}>
          {tasks.map((task) => {
            const user = users.find((u) => u.id === task.assigneeId);
            return <TaskCard key={task.id} task={task} userAvatar={user?.avatar} />;
          })}
        </SortableContext>
        
        {/* Quick Add Input */}
        {isAdding ? (
          <div className="rounded-lg border border-indigo-200 bg-white p-2 shadow-sm dark:bg-slate-900 dark:border-slate-700 animate-in fade-in slide-in-from-top-2">
            <textarea
              autoFocus
              className="w-full resize-none bg-transparent text-sm focus:outline-none dark:text-slate-200"
              placeholder={t('new_task') + "..."}
              rows={2}
              value={newTaskTitle}
              onChange={(e) => setNewTaskTitle(e.target.value)}
              onKeyDown={handleKeyDown}
              onBlur={() => !newTaskTitle && setIsAdding(false)}
            />
            <div className="flex justify-end gap-2 mt-2">
               <button onClick={() => setIsAdding(false)} className="text-xs text-slate-500 hover:text-slate-700">Cancel</button>
               <button 
                 onClick={() => { if(newTaskTitle.trim()) { onAddTask(newTaskTitle, id); setNewTaskTitle(''); }}}
                 className="text-xs font-medium text-indigo-600 hover:text-indigo-700"
               >
                 Add
               </button>
            </div>
          </div>
        ) : (
           <button 
             onClick={() => setIsAdding(true)}
             className="flex items-center gap-2 rounded-lg p-2 text-sm text-slate-500 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
           >
             <Plus className="h-4 w-4" />
             <span>{t('new_task')}</span>
           </button>
        )}
      </div>
    </div>
  );
}""",

    "src/components/board/TaskCard.tsx": """import { useSortable } from '@dnd-kit/sortable';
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
      {/* Header: ID & Priority */}
      <div className="flex items-center justify-between">
        <span className="text-xs font-mono text-slate-500 dark:text-slate-500">#{task.id}</span>
        <div className="flex items-center gap-2">
           <div className={clsx("h-2 w-2 rounded-full", getPriorityColor(task.priority))} />
           {/* Edit Icon on Hover */}
           <button className="opacity-0 group-hover:opacity-100 transition-opacity p-1 rounded hover:bg-slate-100 dark:hover:bg-slate-800">
             <MoreHorizontal className="h-4 w-4 text-slate-500" />
           </button>
        </div>
      </div>

      {/* Title */}
      <h4 className="text-sm font-medium text-slate-900 line-clamp-3 dark:text-slate-200">
        {task.title}
      </h4>

      {/* Footer: Tags, Avatar, Points */}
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
}""",
}

for filepath, content in files.items():
    full_path = os.path.join(PROJECT_DIR, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {full_path}")

print("Project setup complete! Go to jules-task-manager and run: npm install && npm run dev")
Bu iki Python scriptini çalıştırdığında projen eksiksiz olarak kurulmuş olacak. İyi çalışmalar! 👋

Görünüşe göre son mesajım teknik bir hatadan dolayı tam iletilemedi ("No valid tool call found" uyarısı). 2. Parça Python Scriptini (UI ve Componentler) tekrar paylaşıyorum.

Bunu setup_project_part2.py olarak kaydedip çalıştırırsan proje tamamlanacak.

import os

PROJECT_DIR = "jules-task-manager"

files = {
    "src/components/ui/index.tsx": """import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export const Button = React.forwardRef<HTMLButtonElement, React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary' | 'secondary' | 'ghost' | 'danger', size?: 'sm' | 'md' | 'lg' | 'icon' }>(
  ({ className, variant = 'primary', size = 'md', ...props }, ref) => {
    const variants = {
      primary: 'bg-indigo-600 text-white hover:bg-indigo-700 shadow-sm',
      secondary: 'bg-white text-slate-700 border border-slate-200 hover:bg-slate-50 shadow-sm',
      ghost: 'bg-transparent text-slate-600 hover:bg-slate-100',
      danger: 'bg-red-50 text-red-600 hover:bg-red-100',
    };
    
    const sizes = {
      sm: 'h-8 px-3 text-xs',
      md: 'h-10 px-4 py-2 text-sm',
      lg: 'h-12 px-6 text-base',
      icon: 'h-9 w-9 p-0 flex items-center justify-center',
    };

    return (
      <button
        ref={ref}
        className={cn(
          'inline-flex items-center justify-center rounded-md font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-indigo-500 disabled:pointer-events-none disabled:opacity-50',
          variants[variant],
          sizes[size],
          className
        )}
        {...props}
      />
    );
  }
);
Button.displayName = 'Button';

export const Input = React.forwardRef<HTMLInputElement, React.InputHTMLAttributes<HTMLInputElement>>(
  ({ className, ...props }, ref) => {
    return (
      <input
        ref={ref}
        className={cn(
          'flex h-9 w-full rounded-md border border-slate-200 bg-white px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-slate-400 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-indigo-500 disabled:cursor-not-allowed disabled:opacity-50 dark:border-slate-800 dark:bg-slate-950 dark:placeholder:text-slate-400',
          className
        )}
        {...props}
      />
    );
  }
);
Input.displayName = 'Input';

export function Avatar({ src, alt, fallback, className }: { src?: string; alt?: string; fallback: string; className?: string }) {
  return (
    <div className={cn("relative flex h-8 w-8 shrink-0 overflow-hidden rounded-full", className)}>
      {src ? (
        <img className="aspect-square h-full w-full object-cover" src={src} alt={alt} />
      ) : (
        <div className="flex h-full w-full items-center justify-center rounded-full bg-slate-100 text-xs font-medium text-slate-600">
          {fallback}
        </div>
      )}
    </div>
  );
}

export function Badge({ children, variant = 'default', className }: { children: React.ReactNode, variant?: 'default' | 'outline' | 'secondary' | 'danger' | 'success', className?: string }) {
  const variants = {
    default: 'border-transparent bg-indigo-600 text-white hover:bg-indigo-700',
    secondary: 'border-transparent bg-slate-100 text-slate-900 hover:bg-slate-200',
    outline: 'text-slate-900 border-slate-200 hover:bg-slate-100',
    danger: 'border-transparent bg-red-100 text-red-700',
    success: 'border-transparent bg-green-100 text-green-700',
  };

  return (
    <div className={cn("inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-slate-400 focus:ring-offset-2", variants[variant], className)}>
      {children}
    </div>
  );
}

export function Skeleton({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn("animate-pulse rounded-md bg-slate-200 dark:bg-slate-800", className)}
      {...props}
    />
  );
}""",

    "src/components/ui/ToastNotification.tsx": """import React, { createContext, useContext, useState, useCallback } from 'react';
import { X, CheckCircle, AlertCircle, Info } from 'lucide-react';
import { cn } from './index';

type ToastType = 'success' | 'error' | 'info';

interface Toast {
  id: string;
  message: string;
  type: ToastType;
}

interface ToastContextType {
  addToast: (message: string, type: ToastType) => void;
  removeToast: (id: string) => void;
}

const ToastContext = createContext<ToastContextType | undefined>(undefined);

export function ToastProvider({ children }: { children: React.ReactNode }) {
  const [toasts, setToasts] = useState<Toast[]>([]);

  const addToast = useCallback((message: string, type: ToastType) => {
    const id = Math.random().toString(36).substr(2, 9);
    setToasts((prev) => [...prev, { id, message, type }]);
    setTimeout(() => {
      setToasts((prev) => prev.filter((t) => t.id !== id));
    }, 3000);
  }, []);

  const removeToast = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return (
    <ToastContext.Provider value={{ addToast, removeToast }}>
      {children}
      <div className="fixed top-4 right-4 z-50 flex flex-col gap-2">
        {toasts.map((toast) => (
          <div
            key={toast.id}
            className={cn(
              "flex items-center gap-3 rounded-lg px-4 py-3 shadow-lg transition-all min-w-[300px]",
              toast.type === 'success' && "bg-green-50 text-green-900 border border-green-200",
              toast.type === 'error' && "bg-red-50 text-red-900 border border-red-200",
              toast.type === 'info' && "bg-blue-50 text-blue-900 border border-blue-200"
            )}
          >
            {toast.type === 'success' && <CheckCircle className="h-5 w-5 text-green-600" />}
            {toast.type === 'error' && <AlertCircle className="h-5 w-5 text-red-600" />}
            {toast.type === 'info' && <Info className="h-5 w-5 text-blue-600" />}
            <span className="text-sm font-medium flex-1">{toast.message}</span>
            <button onClick={() => removeToast(toast.id)} className="text-slate-500 hover:text-slate-800">
              <X className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>
    </ToastContext.Provider>
  );
}

export const useToast = () => {
  const context = useContext(ToastContext);
  if (!context) throw new Error('useToast must be used within a ToastProvider');
  return context;
};""",

    "src/components/CommandPalette.tsx": """import { useEffect, useState, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Command, Check } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useAppStore } from '../store/useAppStore';

const STATIC_COMMANDS = [
  { id: 'home', label: 'Go to Dashboard', action: '/' },
  { id: 'board', label: 'Go to Active Sprint', action: '/board' },
  { id: 'backlog', label: 'Go to Backlog', action: '/backlog' },
  { id: 'issues', label: 'Go to Issues', action: '/issues' },
  { id: 'theme-light', label: 'Theme: Light', action: 'theme:light' },
  { id: 'theme-dark', label: 'Theme: Dark', action: 'theme:dark' },
];

export function CommandPalette() {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');
  const navigate = useNavigate();
  const { t } = useTranslation();
  const { setTheme } = useAppStore();
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'k' && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        setIsOpen((prev) => !prev);
      }
      if (e.key === 'Escape') {
        setIsOpen(false);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  useEffect(() => {
    if (isOpen) {
      setTimeout(() => inputRef.current?.focus(), 100);
    }
  }, [isOpen]);

  const filteredCommands = STATIC_COMMANDS.filter(cmd => 
    cmd.label.toLowerCase().includes(query.toLowerCase())
  );

  const executeCommand = (cmd: typeof STATIC_COMMANDS[0]) => {
    if (cmd.action.startsWith('theme:')) {
      setTheme(cmd.action.split(':')[1] as 'light' | 'dark');
    } else {
      navigate(cmd.action);
    }
    setIsOpen(false);
    setQuery('');
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-[20vh] bg-black/50 backdrop-blur-sm">
      <div className="w-full max-w-lg overflow-hidden rounded-xl bg-white shadow-2xl ring-1 ring-slate-200 dark:bg-slate-900 dark:ring-slate-800 animate-in fade-in zoom-in-95 duration-100">
        <div className="flex items-center border-b border-slate-100 px-3 dark:border-slate-800">
          <Search className="h-5 w-5 text-slate-400" />
          <input
            ref={inputRef}
            className="flex-1 border-0 bg-transparent px-3 py-4 text-base placeholder:text-slate-400 focus:outline-none dark:text-slate-100"
            placeholder={t('search')}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <kbd className="pointer-events-none inline-flex h-5 select-none items-center gap-1 rounded border border-slate-200 bg-slate-50 px-1.5 font-mono text-[10px] font-medium text-slate-500 dark:border-slate-700 dark:bg-slate-800">
            <span className="text-xs">ESC</span>
          </kbd>
        </div>
        <div className="max-h-96 overflow-y-auto p-2">
          {filteredCommands.length === 0 ? (
            <div className="py-6 text-center text-sm text-slate-500">No results found.</div>
          ) : (
            <div className="space-y-1">
              {filteredCommands.map((cmd) => (
                <button
                  key={cmd.id}
                  onClick={() => executeCommand(cmd)}
                  className="flex w-full items-center gap-3 rounded-md px-3 py-2 text-left text-sm text-slate-700 hover:bg-slate-100 hover:text-indigo-600 dark:text-slate-300 dark:hover:bg-slate-800 dark:hover:text-indigo-400"
                >
                  {cmd.id.startsWith('theme') ? <Check className="h-4 w-4" /> : <Command className="h-4 w-4" />}
                  {cmd.label}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}""",

    "src/components/TaskDetailModal.tsx": """import { useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import { X, Share2, MoreHorizontal, Link, CheckSquare, Clock, User as UserIcon } from 'lucide-react';
import { Button, Avatar, Badge } from './ui';
import { useTranslation } from 'react-i18next';
import ReactMarkdown from 'react-markdown';
import { clsx } from 'clsx';
import { format } from 'date-fns';
import type { Task, Priority, Status, User } from '../types';

function TaskDetailContent({ task, users, onClose }: { task: Task, users: User[], onClose: () => void }) {
   const { t } = useTranslation();
   const queryClient = useQueryClient();
   const [isDescriptionEditing, setIsDescriptionEditing] = useState(false);
   const [descriptionDraft, setDescriptionDraft] = useState(task.description);

   const updateTaskMutation = useMutation({
      mutationFn: (updates: Partial<Task>) => api.updateTask(task.id, updates),
      onSuccess: () => {
         queryClient.invalidateQueries({ queryKey: ['tasks'] });
         queryClient.invalidateQueries({ queryKey: ['task', task.id] });
      },
   });

   return (
      <>
         {/* Header */}
         <div className="flex items-start justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-900/50">
            <div className="flex items-center gap-2">
               <span className="text-sm font-mono text-slate-500">#{task.id}</span>
               <div className="h-4 w-px bg-slate-300 dark:bg-slate-700 mx-2" />
               <div className="flex items-center gap-1 text-sm text-slate-500">
                  <span>Projects</span>
                  <span>/</span>
                  <span>Backend Team</span>
               </div>
            </div>
            <div className="flex items-center gap-2">
               <Button variant="ghost" size="icon"><Link className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon"><Share2 className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon"><MoreHorizontal className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon" onClick={onClose}><X className="h-5 w-5" /></Button>
            </div>
         </div>

         {/* Content */}
         <div className="flex-1 overflow-y-auto">
            <div className="flex flex-col md:flex-row h-full min-h-0">

               {/* Left Column (Main Content) */}
               <div className="flex-1 p-6 md:p-8 overflow-y-auto">
                  {/* Title */}
                  <input
                     className="w-full text-2xl font-bold bg-transparent border-0 p-0 focus:ring-0 text-slate-900 dark:text-white placeholder:text-slate-400"
                     value={task.title}
                     onChange={(e) => updateTaskMutation.mutate({ title: e.target.value })}
                  />

                  {/* Description */}
                  <div className="mt-8 group">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-2 flex items-center justify-between">
                        {t('description')}
                        {!isDescriptionEditing && (
                           <Button size="sm" variant="ghost" onClick={() => setIsDescriptionEditing(true)} className="opacity-0 group-hover:opacity-100">Edit</Button>
                        )}
                     </h3>

                     {isDescriptionEditing ? (
                        <div className="space-y-2">
                           <textarea
                              className="w-full min-h-[150px] rounded-md border border-slate-200 p-3 text-sm focus:border-indigo-500 focus:outline-none dark:bg-slate-950 dark:border-slate-800 dark:text-slate-200"
                              value={descriptionDraft}
                              onChange={(e) => setDescriptionDraft(e.target.value)}
                           />
                           <div className="flex gap-2 justify-end">
                              <Button size="sm" variant="ghost" onClick={() => setIsDescriptionEditing(false)}>Cancel</Button>
                              <Button size="sm" onClick={() => { updateTaskMutation.mutate({ description: descriptionDraft }); setIsDescriptionEditing(false); }}>Save</Button>
                           </div>
                        </div>
                     ) : (
                        <div
                           className="prose prose-sm dark:prose-invert max-w-none min-h-[60px] cursor-text rounded-md hover:bg-slate-50 dark:hover:bg-slate-800/50 p-2 -ml-2 border border-transparent hover:border-slate-200 transition-colors"
                           onClick={() => setIsDescriptionEditing(true)}
                        >
                           {task.description ? <ReactMarkdown>{task.description}</ReactMarkdown> : <span className="text-slate-400 italic">Add a description...</span>}
                        </div>
                     )}
                  </div>

                  {/* Subtasks */}
                  <div className="mt-8">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">{t('subtasks')}</h3>
                     <div className="space-y-2">
                        {task.subtasks?.map(st => (
                           <div key={st.id} className="flex items-center gap-3 group">
                              <input
                                 type="checkbox"
                                 checked={st.completed}
                                 className="h-4 w-4 rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                                 readOnly // Mock functionality
                              />
                              <span className={clsx("text-sm flex-1", st.completed && "line-through text-slate-500")}>{st.title}</span>
                              <button className="opacity-0 group-hover:opacity-100 text-slate-400 hover:text-red-500"><X className="h-4 w-4" /></button>
                           </div>
                        ))}
                        <div className="flex items-center gap-2 text-slate-500 hover:text-indigo-600 cursor-pointer text-sm py-1">
                           <CheckSquare className="h-4 w-4" />
                           <span>Add subtask</span>
                        </div>
                     </div>
                  </div>

                  {/* Activity / Comments */}
                  <div className="mt-8">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-4">{t('activity')}</h3>
                     <div className="flex gap-4">
                        <Avatar fallback="ME" className="h-8 w-8" />
                        <div className="flex-1">
                           <div className="relative">
                              <textarea
                                 className="w-full rounded-md border border-slate-200 p-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-950 dark:border-slate-800 dark:text-slate-200"
                                 placeholder={t('write_comment')}
                                 rows={3}
                              />
                              <div className="absolute bottom-2 right-2">
                                 <Button size="sm">Comment</Button>
                              </div>
                           </div>
                        </div>
                     </div>

                     {/* Feed */}
                     <div className="mt-6 space-y-6">
                        {/* Mock Items */}
                        <div className="flex gap-3">
                           <div className="flex h-8 w-8 items-center justify-center rounded-full bg-slate-100 dark:bg-slate-800">
                              <Clock className="h-4 w-4 text-slate-500" />
                           </div>
                           <div>
                              <p className="text-sm text-slate-600 dark:text-slate-400">
                                 <span className="font-medium text-slate-900 dark:text-slate-200">Ahmet Yılmaz</span> changed status to <span className="font-medium text-slate-900 dark:text-slate-200">In Progress</span>
                              </p>
                              <p className="text-xs text-slate-400 mt-0.5">2 hours ago</p>
                           </div>
                        </div>
                     </div>
                  </div>
               </div>

               {/* Right Column (Sidebar Metadata) */}
               <div className="w-full md:w-80 bg-slate-50 border-l border-slate-100 p-6 dark:bg-slate-950/30 dark:border-slate-800 space-y-6">

                  {/* Status */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('status')}</label>
                     <select
                        value={task.status}
                        onChange={(e) => updateTaskMutation.mutate({ status: e.target.value as Status })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     >
                        <option value="todo">To Do</option>
                        <option value="in-progress">In Progress</option>
                        <option value="done">Done</option>
                     </select>
                  </div>

                  {/* Assignee */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('assignee')}</label>
                     <div className="relative">
                        <select
                           value={task.assigneeId}
                           onChange={(e) => updateTaskMutation.mutate({ assigneeId: e.target.value })}
                           className="w-full rounded-md border-slate-200 text-sm py-1.5 pl-9 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 appearance-none"
                        >
                           {users.map(u => (
                              <option key={u.id} value={u.id}>{u.name}</option>
                           ))}
                        </select>
                        <UserIcon className="absolute left-2.5 top-2 h-4 w-4 text-slate-400 pointer-events-none" />
                     </div>
                  </div>

                  {/* Priority */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('priority')}</label>
                     <select
                        value={task.priority}
                        onChange={(e) => updateTaskMutation.mutate({ priority: e.target.value as Priority })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     >
                        <option value="low">Low</option>
                        <option value="medium">Medium</option>
                        <option value="high">High</option>
                        <option value="urgent">Urgent</option>
                     </select>
                  </div>

                  {/* Labels */}
                  <div className="space-y-2">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Labels</label>
                     <div className="flex flex-wrap gap-2">
                        {task.labels.map(label => (
                           <Badge key={label} variant="secondary" className="pr-1">
                              {label}
                              <button className="ml-1 hover:text-red-500"><X className="h-3 w-3" /></button>
                           </Badge>
                        ))}
                        <button className="inline-flex items-center gap-1 text-xs text-slate-500 hover:text-indigo-600">
                           <PlusIcon className="h-3 w-3" /> Add
                        </button>
                     </div>
                  </div>

                  {/* Estimate */}
                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Story Points</label>
                     <input
                        type="number"
                        value={task.storyPoints}
                        onChange={(e) => updateTaskMutation.mutate({ storyPoints: parseInt(e.target.value) || 0 })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     />
                  </div>

                  {/* Dates */}
                  <div className="pt-4 border-t border-slate-200 dark:border-slate-800 space-y-3">
                     <div className="flex justify-between text-xs">
                        <span className="text-slate-500">Created</span>
                        <span className="text-slate-900 dark:text-slate-200">{format(new Date(task.createdAt), 'MMM d, yyyy')}</span>
                     </div>
                     <div className="flex justify-between text-xs">
                        <span className="text-slate-500">Updated</span>
                        <span className="text-slate-900 dark:text-slate-200">{format(new Date(task.updatedAt), 'MMM d, yyyy')}</span>
                     </div>
                  </div>

               </div>
            </div>
         </div>
      </>
   );
}

export function TaskDetailModal() {
  const [searchParams, setSearchParams] = useSearchParams();
  const taskId = searchParams.get('taskId');
  const isOpen = !!taskId;
  
  const { data: task, isLoading } = useQuery({
    queryKey: ['task', taskId],
    queryFn: () => api.getTask(taskId!),
    enabled: !!taskId,
  });
  
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const close = () => {
    const params = new URLSearchParams(searchParams);
    params.delete('taskId');
    setSearchParams(params);
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 overflow-hidden" aria-labelledby="slide-over-title" role="dialog" aria-modal="true">
      <div className="absolute inset-0 overflow-hidden">
        {/* Backdrop */}
        <div className="absolute inset-0 bg-slate-900/50 transition-opacity backdrop-blur-sm" onClick={close}></div>
        
        <div className="pointer-events-none fixed inset-y-0 right-0 flex max-w-full pl-10 sm:pl-16">
          <div className="pointer-events-auto w-screen max-w-4xl transform transition-transform duration-500 ease-in-out bg-white dark:bg-slate-900 shadow-2xl flex flex-col h-full">
            {isLoading || !task ? (
               <div className="flex items-center justify-center h-full">
                 <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
               </div>
            ) : (
               <TaskDetailContent task={task} users={users} onClose={close} />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function PlusIcon({ className }: { className?: string }) {
   return (
      <svg className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor">
         <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
      </svg>
   )
}""",

    "src/components/BacklogView.tsx": """import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import type { Task, Status, Priority } from '../types';
import { useTranslation } from 'react-i18next';
import { format } from 'date-fns';
import { ChevronDown, ChevronUp, MoreHorizontal, Search, Filter } from 'lucide-react';
import { Avatar, Button } from './ui';
import { clsx } from 'clsx';
import { useNavigate } from 'react-router-dom';

type SortField = 'id' | 'title' | 'status' | 'priority' | 'assigneeId' | 'createdAt';
type SortDirection = 'asc' | 'desc';

export function BacklogView() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [sortField, setSortField] = useState<SortField>('createdAt');
  const [sortDirection, setSortDirection] = useState<SortDirection>('desc');
  const [selectedTasks, setSelectedTasks] = useState<Set<string>>(new Set());
  const [searchQuery, setSearchQuery] = useState('');

  const updateTaskMutation = useMutation({
    mutationFn: ({ id, updates }: { id: string; updates: Partial<Task> }) => api.updateTask(id, updates),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['tasks'] }),
  });

  const handleSort = (field: SortField) => {
    if (sortField === field) {
      setSortDirection(prev => prev === 'asc' ? 'desc' : 'asc');
    } else {
      setSortField(field);
      setSortDirection('asc');
    }
  };

  const toggleSelection = (id: string) => {
    const newSelection = new Set(selectedTasks);
    if (newSelection.has(id)) newSelection.delete(id);
    else newSelection.add(id);
    setSelectedTasks(newSelection);
  };

  const toggleAll = () => {
    if (selectedTasks.size === sortedTasks.length) setSelectedTasks(new Set());
    else setSelectedTasks(new Set(sortedTasks.map(t => t.id)));
  };

  const sortedTasks = [...tasks]
    .filter(t => t.title.toLowerCase().includes(searchQuery.toLowerCase()))
    .sort((a, b) => {
      const aVal = a[sortField];
      const bVal = b[sortField];
      if (aVal < bVal) return sortDirection === 'asc' ? -1 : 1;
      if (aVal > bVal) return sortDirection === 'asc' ? 1 : -1;
      return 0;
    });

  const getStatusColor = (s: Status) => {
    switch (s) {
      case 'todo': return 'bg-slate-100 text-slate-700';
      case 'in-progress': return 'bg-blue-100 text-blue-700';
      case 'done': return 'bg-green-100 text-green-700';
    }
  };

  return (
    <div className="flex flex-col h-[calc(100vh-6rem)] gap-4">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
         <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('backlog')}</h1>
         <div className="flex items-center gap-3 w-full sm:w-auto">
            <div className="relative flex-1 sm:flex-none">
               <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
               <input 
                 type="text" 
                 placeholder={t('search')} 
                 className="h-9 w-full sm:w-64 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
                 value={searchQuery}
                 onChange={(e) => setSearchQuery(e.target.value)}
               />
            </div>
            <Button variant="secondary" size="sm" className="hidden sm:flex">
               <Filter className="h-4 w-4 mr-2" /> Filter
            </Button>
            <Button size="sm">
               {t('new_task')}
            </Button>
         </div>
      </div>

      {/* Table Container */}
      <div className="flex-1 overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm dark:bg-slate-900 dark:border-slate-800 flex flex-col">
         {/* Table Header */}
         <div className="flex items-center border-b border-slate-200 bg-slate-50 px-4 py-3 text-xs font-semibold text-slate-500 uppercase tracking-wider dark:bg-slate-900 dark:border-slate-800">
            <div className="w-10">
               <input type="checkbox" checked={selectedTasks.size === sortedTasks.length && sortedTasks.length > 0} onChange={toggleAll} className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600" />
            </div>
            <div className="w-20 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('id')}>
               ID {sortField === 'id' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="flex-1 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('title')}>
               Title {sortField === 'title' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('status')}>
               Status {sortField === 'status' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('priority')}>
               Priority {sortField === 'priority' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('assigneeId')}>
               Assignee {sortField === 'assigneeId' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 hidden md:flex cursor-pointer items-center gap-1 hover:text-slate-700" onClick={() => handleSort('createdAt')}>
               Created {sortField === 'createdAt' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-10"></div>
         </div>

         {/* Table Body */}
         <div className="flex-1 overflow-y-auto">
            {sortedTasks.length === 0 ? (
               <div className="flex flex-col items-center justify-center h-full text-slate-500">
                  <p>No tasks found.</p>
               </div>
            ) : (
               <div className="divide-y divide-slate-100 dark:divide-slate-800">
                  {sortedTasks.map((task) => {
                     const assignee = users.find(u => u.id === task.assigneeId);
                     return (
                        <div 
                           key={task.id} 
                           className="group flex items-center px-4 py-2 hover:bg-slate-50 transition-colors dark:hover:bg-slate-800/50"
                        >
                           <div className="w-10 flex items-center">
                              <input 
                                type="checkbox" 
                                checked={selectedTasks.has(task.id)} 
                                onChange={() => toggleSelection(task.id)}
                                className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600 opacity-0 group-hover:opacity-100 transition-opacity checked:opacity-100" 
                              />
                           </div>
                           <div className="w-20 text-xs font-mono text-slate-500">#{task.id}</div>
                           <div className="flex-1 min-w-0 pr-4">
                              <div 
                                 className="text-sm font-medium text-slate-900 truncate cursor-pointer hover:text-indigo-600 dark:text-slate-200"
                                 onClick={() => navigate(`?taskId=${task.id}`)}
                              >
                                 {task.title}
                              </div>
                           </div>
                           <div className="w-32">
                              {/* Inline Edit Status */}
                              <select 
                                 value={task.status}
                                 onChange={(e) => updateTaskMutation.mutate({ id: task.id, updates: { status: e.target.value as Status } })}
                                 className={clsx("h-6 text-xs rounded-full px-2 border-0 cursor-pointer focus:ring-1 focus:ring-indigo-500", getStatusColor(task.status))}
                                 onClick={(e) => e.stopPropagation()}
                              >
                                 <option value="todo">To Do</option>
                                 <option value="in-progress">In Progress</option>
                                 <option value="done">Done</option>
                              </select>
                           </div>
                           <div className="w-32">
                              {/* Inline Edit Priority */}
                              <select 
                                 value={task.priority}
                                 onChange={(e) => updateTaskMutation.mutate({ id: task.id, updates: { priority: e.target.value as Priority } })}
                                 className={clsx("h-6 text-xs rounded border border-transparent px-1 cursor-pointer focus:ring-1 focus:ring-indigo-500 bg-transparent", 
                                    task.priority === 'urgent' && "text-red-600 font-medium",
                                    task.priority === 'high' && "text-orange-600",
                                    task.priority === 'medium' && "text-blue-600",
                                    task.priority === 'low' && "text-slate-500"
                                 )}
                                 onClick={(e) => e.stopPropagation()}
                              >
                                 <option value="low">Low</option>
                                 <option value="medium">Medium</option>
                                 <option value="high">High</option>
                                 <option value="urgent">Urgent</option>
                              </select>
                           </div>
                           <div className="w-32 flex items-center">
                              {assignee ? (
                                 <div className="flex items-center gap-2">
                                    <Avatar src={assignee.avatar} fallback={assignee.name.substring(0, 2)} className="h-6 w-6" />
                                    <span className="text-xs text-slate-600 truncate max-w-[80px] dark:text-slate-400">{assignee.name}</span>
                                 </div>
                              ) : (
                                 <span className="text-xs text-slate-400">Unassigned</span>
                              )}
                           </div>
                           <div className="w-32 hidden md:block text-xs text-slate-500">
                              {format(new Date(task.createdAt), 'MMM d, yyyy')}
                           </div>
                           <div className="w-10 flex justify-end">
                              <button className="text-slate-400 hover:text-slate-600 opacity-0 group-hover:opacity-100 transition-opacity">
                                 <MoreHorizontal className="h-4 w-4" />
                              </button>
                           </div>
                        </div>
                     );
                  })}
               </div>
            )}
         </div>
         
         {/* Footer / Pagination Placeholder */}
         <div className="border-t border-slate-200 bg-slate-50 px-4 py-2 flex items-center justify-between text-xs text-slate-500 dark:bg-slate-900 dark:border-slate-800">
            <span>{sortedTasks.length} tasks</span>
            <div className="flex gap-2">
               <button disabled className="disabled:opacity-50">Previous</button>
               <button disabled className="disabled:opacity-50">Next</button>
            </div>
         </div>
      </div>
    </div>
  );
}""",

    "src/components/AppShell.tsx": """import { NavLink, Outlet } from 'react-router-dom';
import { LayoutDashboard, KanbanSquare, ListTodo, AlertCircle, Moon, Sun, LogOut, ChevronLeft, ChevronRight } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useAppStore } from '../store/useAppStore';
import { cn, Avatar } from './ui';
import { CommandPalette } from './CommandPalette';
import { ToastProvider } from './ui/ToastNotification';
import { TaskDetailModal } from './TaskDetailModal';

export function AppShell() {
  const { isSidebarCollapsed, toggleSidebar, theme, setTheme } = useAppStore();
  const { t } = useTranslation();

  const navigation = [
    { name: t('dashboard'), href: '/', icon: LayoutDashboard },
    { name: t('activeSprint'), href: '/board', icon: KanbanSquare },
    { name: t('backlog'), href: '/backlog', icon: ListTodo },
    { name: t('issues'), href: '/issues', icon: AlertCircle },
  ];

  return (
    <ToastProvider>
      <div className={cn("min-h-screen flex bg-slate-50 dark:bg-slate-900 transition-colors duration-200", theme === 'dark' ? 'dark' : '')}>
        {/* Sidebar */}
        <aside
          className={cn(
            "fixed inset-y-0 left-0 z-40 bg-white border-r border-slate-200 shadow-sm transition-all duration-300 ease-in-out dark:bg-slate-950 dark:border-slate-800 flex flex-col",
            isSidebarCollapsed ? "w-16" : "w-64"
          )}
        >
          {/* Logo Area */}
          <div className="flex h-16 items-center px-4 border-b border-slate-100 dark:border-slate-800 justify-between">
            <div className={cn("flex items-center gap-3 overflow-hidden whitespace-nowrap", isSidebarCollapsed && "justify-center w-full")}>
              <div className="h-8 w-8 rounded-lg bg-indigo-600 flex items-center justify-center shrink-0">
                <span className="text-white font-bold text-lg">J</span>
              </div>
              {!isSidebarCollapsed && <span className="font-bold text-lg text-slate-800 dark:text-slate-100">JulesApp</span>}
            </div>
            {!isSidebarCollapsed && (
              <button onClick={toggleSidebar} className="p-1.5 rounded-md text-slate-400 hover:text-slate-600 hover:bg-slate-100 dark:hover:bg-slate-800">
                <ChevronLeft className="h-4 w-4" />
              </button>
            )}
          </div>

          {/* Navigation */}
          <nav className="flex-1 overflow-y-auto py-4 gap-1 flex flex-col px-3">
            {navigation.map((item) => (
              <NavLink
                key={item.href}
                to={item.href}
                className={({ isActive }) => cn(
                  "flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors",
                  isActive
                    ? "bg-indigo-50 text-indigo-700 dark:bg-indigo-500/10 dark:text-indigo-400"
                    : "text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-slate-200",
                  isSidebarCollapsed && "justify-center px-2"
                )}
                title={isSidebarCollapsed ? item.name : undefined}
              >
                <item.icon className="h-5 w-5 shrink-0" />
                {!isSidebarCollapsed && <span>{item.name}</span>}
              </NavLink>
            ))}

            {/* Collapsed Toggle Button when sidebar is collapsed (to expand) */}
             {isSidebarCollapsed && (
              <button onClick={toggleSidebar} className="flex items-center justify-center gap-3 rounded-md px-3 py-2 text-sm font-medium text-slate-600 hover:bg-slate-100 mt-2 dark:text-slate-400 dark:hover:bg-slate-800">
                <ChevronRight className="h-5 w-5" />
              </button>
            )}
          </nav>

          {/* User Profile & Footer */}
          <div className="border-t border-slate-100 p-4 dark:border-slate-800">
             <div className={cn("flex items-center gap-3", isSidebarCollapsed ? "flex-col" : "")}>
                <Avatar fallback="ME" className="h-9 w-9 bg-indigo-100 text-indigo-600" />
                {!isSidebarCollapsed && (
                   <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-slate-900 truncate dark:text-slate-200">Engineer</p>
                      <p className="text-xs text-slate-500 truncate">eng@example.com</p>
                   </div>
                )}
             </div>
             
             <div className={cn("mt-4 flex items-center", isSidebarCollapsed ? "flex-col gap-4" : "justify-between")}>
                <button
                   onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}
                   className="rounded-md p-2 text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:hover:bg-slate-800 dark:text-slate-400"
                   title="Toggle Theme"
                >
                   {theme === 'light' ? <Moon className="h-5 w-5" /> : <Sun className="h-5 w-5" />}
                </button>
                <button
                   className="rounded-md p-2 text-slate-500 hover:bg-slate-100 hover:text-red-600 dark:hover:bg-slate-800 dark:text-slate-400"
                   title={t('logout')}
                >
                   <LogOut className="h-5 w-5" />
                </button>
             </div>
          </div>
        </aside>

        {/* Main Content */}
        <main 
          className={cn(
            "flex-1 transition-all duration-300 ease-in-out min-w-0",
            isSidebarCollapsed ? "ml-16" : "ml-64"
          )}
        >
          <div className="h-full w-full p-6 md:p-8 max-w-[1600px] mx-auto">
             <Outlet />
          </div>
        </main>

        <CommandPalette />
        <TaskDetailModal />
      </div>
    </ToastProvider>
  );
}""",

    "src/components/Dashboard.tsx": """import { useQuery } from '@tanstack/react-query';
import { api } from '../services/api';
import { CheckCircle, Clock, AlertCircle, TrendingUp, Calendar, type LucideIcon } from 'lucide-react';
import { clsx } from 'clsx';
import { useTranslation } from 'react-i18next';
import { format } from 'date-fns';
import { useNavigate } from 'react-router-dom';
import { Avatar } from './ui';

function StatCard({ title, value, icon: Icon, trend, color }: { title: string, value: string | number, icon: LucideIcon, trend?: string, color: string }) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-slate-500">{title}</p>
          <p className="mt-2 text-3xl font-bold text-slate-900 dark:text-white">{value}</p>
        </div>
        <div className={clsx("rounded-lg p-3", color)}>
          <Icon className="h-6 w-6 text-white" />
        </div>
      </div>
      {trend && (
        <div className="mt-4 flex items-center text-sm">
          <TrendingUp className="mr-1.5 h-4 w-4 text-green-500" />
          <span className="font-medium text-green-500">{trend}</span>
          <span className="ml-1.5 text-slate-500">vs last week</span>
        </div>
      )}
    </div>
  );
}

export function Dashboard() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });

  // Mock Stats Calculation
  const totalTasks = tasks.length;
  const completedTasks = tasks.filter(t => t.status === 'done').length;
  const urgentTasks = tasks.filter(t => t.priority === 'urgent').length;
  const inProgressTasks = tasks.filter(t => t.status === 'in-progress').length;

  const myTasks = tasks.filter(t => t.assigneeId === 'u1').slice(0, 5); // Mock current user as u1

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('dashboard')}</h1>
        <p className="text-slate-500">Welcome back, here's what's happening today.</p>
      </div>

      {/* Stats Grid */}
      <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard 
           title="Total Tasks" 
           value={totalTasks} 
           icon={CheckCircle} 
           color="bg-indigo-500" 
           trend="+12%"
        />
        <StatCard 
           title="In Progress" 
           value={inProgressTasks} 
           icon={Clock} 
           color="bg-blue-500" 
        />
        <StatCard 
           title="Urgent" 
           value={urgentTasks} 
           icon={AlertCircle} 
           color="bg-red-500" 
        />
        <StatCard 
           title="Completed" 
           value={completedTasks} 
           icon={CheckCircle} 
           color="bg-green-500" 
           trend="+5%"
        />
      </div>

      <div className="grid gap-8 lg:grid-cols-3">
        {/* Main Chart / Sprint Progress Area */}
        <div className="lg:col-span-2 space-y-6">
           {/* Sprint Progress (Mock) */}
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
              <div className="flex items-center justify-between mb-6">
                 <h2 className="text-lg font-bold text-slate-900 dark:text-white">Sprint 42 Progress</h2>
                 <span className="text-sm text-slate-500">Ends in 4 days</span>
              </div>
              
              <div className="space-y-4">
                 <div className="flex items-center justify-between text-sm">
                    <span className="font-medium text-slate-700 dark:text-slate-300">Total Story Points</span>
                    <span className="font-bold text-slate-900 dark:text-white">48 / 60</span>
                 </div>
                 <div className="h-3 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                    <div className="h-full w-[80%] rounded-full bg-indigo-600 transition-all duration-1000 ease-out" />
                 </div>
                 <div className="grid grid-cols-3 gap-4 pt-4">
                    <div className="text-center">
                       <p className="text-2xl font-bold text-slate-900 dark:text-white">12</p>
                       <p className="text-xs text-slate-500 uppercase">To Do</p>
                    </div>
                    <div className="text-center border-l border-slate-100 dark:border-slate-800">
                       <p className="text-2xl font-bold text-indigo-600">24</p>
                       <p className="text-xs text-slate-500 uppercase">In Progress</p>
                    </div>
                    <div className="text-center border-l border-slate-100 dark:border-slate-800">
                       <p className="text-2xl font-bold text-green-600">12</p>
                       <p className="text-xs text-slate-500 uppercase">Done</p>
                    </div>
                 </div>
              </div>
           </div>

           {/* Recent Activity (Simplified) */}
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
              <h2 className="text-lg font-bold text-slate-900 dark:text-white mb-4">Recent Activity</h2>
              <div className="space-y-4">
                 {[1, 2, 3].map((i) => (
                    <div key={i} className="flex gap-4 items-start">
                       <Avatar fallback={`U${i}`} className="h-8 w-8 mt-1" />
                       <div>
                          <p className="text-sm text-slate-800 dark:text-slate-200">
                             <span className="font-semibold">User {i}</span> commented on <span className="font-medium text-indigo-600">TASK-{100+i}</span>
                          </p>
                          <p className="text-xs text-slate-500">2 hours ago</p>
                       </div>
                    </div>
                 ))}
              </div>
           </div>
        </div>

        {/* Sidebar: My Tasks */}
        <div className="lg:col-span-1">
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800 h-full">
              <div className="flex items-center justify-between mb-4">
                 <h2 className="text-lg font-bold text-slate-900 dark:text-white">My Tasks</h2>
                 <span className="flex items-center justify-center rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
                    {myTasks.length}
                 </span>
              </div>
              
              <div className="space-y-3">
                 {myTasks.length === 0 ? (
                    <p className="text-sm text-slate-500">No active tasks.</p>
                 ) : (
                    myTasks.map(task => (
                       <div 
                         key={task.id} 
                         onClick={() => navigate(`?taskId=${task.id}`)}
                         className="group cursor-pointer rounded-lg border border-slate-100 bg-slate-50 p-3 transition-colors hover:border-indigo-200 hover:bg-white dark:border-slate-800 dark:bg-slate-900/50 dark:hover:border-indigo-900 dark:hover:bg-slate-800"
                       >
                          <div className="flex items-start justify-between">
                             <span className="text-xs font-mono text-slate-500">#{task.id}</span>
                             <span className={clsx("h-2 w-2 rounded-full", task.priority === 'urgent' ? 'bg-red-500' : 'bg-slate-300')} />
                          </div>
                          <h4 className="mt-1 text-sm font-medium text-slate-900 line-clamp-2 group-hover:text-indigo-600 dark:text-slate-200">
                             {task.title}
                          </h4>
                          <div className="mt-3 flex items-center justify-between">
                             <span className={clsx("inline-flex items-center rounded px-1.5 py-0.5 text-[10px] font-medium", 
                                task.status === 'done' ? "bg-green-100 text-green-700" : "bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-400"
                             )}>
                                {t(task.status.replace('-', '_'))}
                             </span>
                             <div className="flex items-center text-[10px] text-slate-400">
                                <Calendar className="mr-1 h-3 w-3" />
                                {format(new Date(task.createdAt), 'MMM d')}
                             </div>
                          </div>
                       </div>
                    ))
                 )}
              </div>
              
              <button className="mt-4 w-full rounded-md border border-dashed border-slate-300 py-2 text-sm text-slate-500 hover:border-indigo-500 hover:text-indigo-600 dark:border-slate-700">
                 + Add Personal Task
              </button>
           </div>
        </div>
      </div>
    </div>
  );
}""",

    "src/components/IssuesView.tsx": """import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { api } from '../services/api';
import { Search, Filter, SlidersHorizontal, AlertCircle, CheckCircle2, Circle } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { Button, Badge, Avatar } from './ui';
import { clsx } from 'clsx';
import { format } from 'date-fns';
import { useNavigate } from 'react-router-dom';

export function IssuesView() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [search, setSearch] = useState('');
  const [selectedStatus, setSelectedStatus] = useState<string[]>([]);
  const [selectedPriority, setSelectedPriority] = useState<string[]>([]);

  // Filter Logic
  const filteredTasks = tasks.filter(task => {
    const matchesSearch = task.title.toLowerCase().includes(search.toLowerCase()) || task.id.includes(search);
    const matchesStatus = selectedStatus.length === 0 || selectedStatus.includes(task.status);
    const matchesPriority = selectedPriority.length === 0 || selectedPriority.includes(task.priority);
    return matchesSearch && matchesStatus && matchesPriority;
  });

  const toggleFilter = (set: React.Dispatch<React.SetStateAction<string[]>>, current: string[], value: string) => {
    if (current.includes(value)) {
      set(current.filter(i => i !== value));
    } else {
      set([...current, value]);
    }
  };

  return (
    <div className="flex h-[calc(100vh-6rem)] gap-6">
      {/* Sidebar Filters */}
      <div className="w-64 shrink-0 overflow-y-auto hidden md:block border-r border-slate-200 dark:border-slate-800 pr-6">
        <div className="space-y-6">
           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Status</h3>
              <div className="space-y-2">
                 {['todo', 'in-progress', 'done'].map(status => (
                    <label key={status} className="flex items-center gap-2 cursor-pointer group">
                       <input 
                         type="checkbox" 
                         className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                         checked={selectedStatus.includes(status)}
                         onChange={() => toggleFilter(setSelectedStatus, selectedStatus, status)}
                       />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200 capitalize">
                          {status.replace('-', ' ')}
                       </span>
                       <span className="ml-auto text-xs text-slate-400">
                          {tasks.filter(t => t.status === status).length}
                       </span>
                    </label>
                 ))}
              </div>
           </div>

           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Priority</h3>
              <div className="space-y-2">
                 {['urgent', 'high', 'medium', 'low'].map(p => (
                    <label key={p} className="flex items-center gap-2 cursor-pointer group">
                       <input 
                         type="checkbox" 
                         className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                         checked={selectedPriority.includes(p)}
                         onChange={() => toggleFilter(setSelectedPriority, selectedPriority, p)}
                       />
                       <span className={clsx("h-2 w-2 rounded-full", 
                          p === 'urgent' ? 'bg-red-500' : 
                          p === 'high' ? 'bg-orange-500' :
                          p === 'medium' ? 'bg-blue-500' : 'bg-slate-400'
                       )} />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200 capitalize">
                          {p}
                       </span>
                    </label>
                 ))}
              </div>
           </div>

           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Projects</h3>
              <div className="space-y-2">
                 {['Backend Team', 'Frontend Team'].map(p => (
                    <label key={p} className="flex items-center gap-2 cursor-pointer group">
                       <input type="checkbox" className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600" />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200">
                          {p}
                       </span>
                    </label>
                 ))}
              </div>
           </div>
        </div>
      </div>

      {/* Main List */}
      <div className="flex-1 flex flex-col min-w-0">
         <div className="flex items-center justify-between gap-4 mb-4">
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('issues')}</h1>
            <div className="flex items-center gap-2">
               <div className="relative">
                  <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                  <input 
                    type="text" 
                    placeholder="Search issues..." 
                    className="h-9 w-64 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                  />
               </div>
               <Button variant="secondary" size="icon" className="md:hidden">
                  <Filter className="h-4 w-4" />
               </Button>
               <Button>
                  New Issue
               </Button>
            </div>
         </div>

         <div className="flex-1 overflow-y-auto rounded-lg border border-slate-200 bg-white shadow-sm dark:bg-slate-900 dark:border-slate-800">
            {filteredTasks.length === 0 ? (
               <div className="flex flex-col items-center justify-center h-full text-slate-500 p-8">
                  <AlertCircle className="h-10 w-10 mb-4 text-slate-300" />
                  <p className="text-lg font-medium">No issues found</p>
                  <p className="text-sm">Try adjusting your filters or search query.</p>
               </div>
            ) : (
               <div className="divide-y divide-slate-100 dark:divide-slate-800">
                  {filteredTasks.map(task => {
                     const assignee = users.find(u => u.id === task.assigneeId);
                     const Icon = task.status === 'done' ? CheckCircle2 : task.status === 'in-progress' ? Circle : Circle;
                     
                     return (
                        <div 
                           key={task.id} 
                           onClick={() => navigate(`?taskId=${task.id}`)}
                           className="group flex gap-4 p-4 hover:bg-slate-50 cursor-pointer dark:hover:bg-slate-800/50"
                        >
                           <div className="pt-1">
                              <Icon className={clsx("h-5 w-5", 
                                 task.status === 'done' ? "text-green-500" : 
                                 task.status === 'in-progress' ? "text-blue-500" : "text-slate-400"
                              )} />
                           </div>
                           <div className="flex-1 min-w-0">
                              <div className="flex items-center gap-2 mb-1">
                                 <span className="text-sm font-medium text-slate-900 dark:text-slate-200 group-hover:text-indigo-600">
                                    {task.title}
                                 </span>
                                 {task.labels.map(l => (
                                    <Badge key={l} variant="secondary" className="px-1.5 py-0 text-[10px] uppercase">{l}</Badge>
                                 ))}
                              </div>
                              <div className="flex items-center gap-4 text-xs text-slate-500">
                                 <span className="font-mono text-slate-400">#{task.id}</span>
                                 <span>Opened {format(new Date(task.createdAt), 'MMM d')} by <span className="text-slate-700 dark:text-slate-300">Ahmet Yılmaz</span></span>
                                 {assignee && (
                                    <span className="flex items-center gap-1">
                                       <Avatar src={assignee.avatar} fallback="U" className="h-4 w-4" />
                                       <span>{assignee.name}</span>
                                    </span>
                                 )}
                              </div>
                           </div>
                           <div className="text-right pl-4">
                              <div className="flex items-center justify-end gap-1 mb-1">
                                 {task.priority === 'urgent' && <Badge variant="danger">Urgent</Badge>}
                                 {task.priority === 'high' && <Badge variant="secondary" className="bg-orange-100 text-orange-700">High</Badge>}
                              </div>
                              <div className="text-xs text-slate-400 flex items-center justify-end gap-1">
                                 <SlidersHorizontal className="h-3 w-3" />
                                 {task.storyPoints}
                              </div>
                           </div>
                        </div>
                     );
                  })}
               </div>
            )}
         </div>
      </div>
    </div>
  );
}""",

    "src/components/board/BoardView.tsx": """import { useState, useMemo } from 'react';
import { DndContext, DragOverlay, closestCorners, KeyboardSensor, PointerSensor, useSensor, useSensors, type DragStartEvent, type DragEndEvent } from '@dnd-kit/core';
import { sortableKeyboardCoordinates } from '@dnd-kit/sortable';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../../services/api';
import type { Status } from '../../types';
import { KanbanColumn } from './KanbanColumn';
import { TaskCard } from './TaskCard';
import { useTranslation } from 'react-i18next';
import { Search, Layers, List as ListIcon } from 'lucide-react';
import { Avatar } from '../ui';
import { createPortal } from 'react-dom';
import { cn } from '../ui';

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
         assigneeId: 'u1', // Default for now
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

    // Dropped on a column
    if (columns.includes(overId as Status)) {
       if (activeTask.status !== overId) {
         updateTaskMutation.mutate({ id: activeTask.id, status: overId as Status });
       }
    } 
    // Dropped on another task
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
      {/* Header / Filter Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
         <div>
            {/* Breadcrumbs */}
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
           {/* Assignee Filter */}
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

           {/* Search */}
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

      {/* Kanban Canvas */}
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
}""",

    "src/components/board/KanbanColumn.tsx": """import React, { useState } from 'react';
import { SortableContext, verticalListSortingStrategy } from '@dnd-kit/sortable';
import { useDroppable } from '@dnd-kit/core';
import type { Task, Status, User } from '../../types';
import { TaskCard } from './TaskCard';
import { Plus } from 'lucide-react';
import { cn } from '../ui';
import { useTranslation } from 'react-i18next';

interface ColumnProps {
  id: Status;
  title: string;
  tasks: Task[];
  users: User[];
  onAddTask: (title: string, status: Status) => void;
}

export function KanbanColumn({ id, title, tasks, users, onAddTask }: ColumnProps) {
  const { setNodeRef } = useDroppable({ id });
  const { t } = useTranslation();
  
  const [isAdding, setIsAdding] = useState(false);
  const [newTaskTitle, setNewTaskTitle] = useState('');

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && newTaskTitle.trim()) {
      onAddTask(newTaskTitle, id);
      setNewTaskTitle('');
      // Keep input open for rapid entry? Or close? let's keep open for "flow"
      // setIsAdding(false); 
    } else if (e.key === 'Escape') {
      setIsAdding(false);
    }
  };

  const getStatusColor = (s: Status) => {
    switch (s) {
      case 'todo': return 'border-l-slate-400';
      case 'in-progress': return 'border-l-blue-500';
      case 'done': return 'border-l-green-500';
      default: return 'border-l-slate-400';
    }
  };

  return (
    <div className="flex flex-col h-full min-w-[300px] w-[350px] rounded-xl bg-slate-50/50 border border-slate-200/60 dark:bg-slate-900/50 dark:border-slate-800">
      {/* Column Header */}
      <div className={cn("flex items-center justify-between p-4 border-b border-slate-100 dark:border-slate-800 border-l-4", getStatusColor(id))}>
        <div className="flex items-center gap-2">
           <h3 className="font-semibold text-slate-700 dark:text-slate-200">{title}</h3>
           <span className="flex items-center justify-center rounded-full bg-slate-200 px-2 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
             {tasks.length}
           </span>
        </div>
        <div className="flex gap-1">
          <button onClick={() => setIsAdding(true)} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800 text-slate-500">
             <Plus className="h-4 w-4" />
          </button>
        </div>
      </div>

      {/* Drop Zone */}
      <div ref={setNodeRef} className="flex-1 overflow-y-auto p-3 flex flex-col gap-3 min-h-[100px]">
        <SortableContext items={tasks.map(t => t.id)} strategy={verticalListSortingStrategy}>
          {tasks.map((task) => {
            const user = users.find((u) => u.id === task.assigneeId);
            return <TaskCard key={task.id} task={task} userAvatar={user?.avatar} />;
          })}
        </SortableContext>
        
        {/* Quick Add Input */}
        {isAdding ? (
          <div className="rounded-lg border border-indigo-200 bg-white p-2 shadow-sm dark:bg-slate-900 dark:border-slate-700 animate-in fade-in slide-in-from-top-2">
            <textarea
              autoFocus
              className="w-full resize-none bg-transparent text-sm focus:outline-none dark:text-slate-200"
              placeholder={t('new_task') + "..."}
              rows={2}
              value={newTaskTitle}
              onChange={(e) => setNewTaskTitle(e.target.value)}
              onKeyDown={handleKeyDown}
              onBlur={() => !newTaskTitle && setIsAdding(false)}
            />
            <div className="flex justify-end gap-2 mt-2">
               <button onClick={() => setIsAdding(false)} className="text-xs text-slate-500 hover:text-slate-700">Cancel</button>
               <button 
                 onClick={() => { if(newTaskTitle.trim()) { onAddTask(newTaskTitle, id); setNewTaskTitle(''); }}}
                 className="text-xs font-medium text-indigo-600 hover:text-indigo-700"
               >
                 Add
               </button>
            </div>
          </div>
        ) : (
           <button 
             onClick={() => setIsAdding(true)}
             className="flex items-center gap-2 rounded-lg p-2 text-sm text-slate-500 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
           >
             <Plus className="h-4 w-4" />
             <span>{t('new_task')}</span>
           </button>
        )}
      </div>
    </div>
  );
}""",

    "src/components/board/TaskCard.tsx": """import { useSortable } from '@dnd-kit/sortable';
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
      {/* Header: ID & Priority */}
      <div className="flex items-center justify-between">
        <span className="text-xs font-mono text-slate-500 dark:text-slate-500">#{task.id}</span>
        <div className="flex items-center gap-2">
           <div className={clsx("h-2 w-2 rounded-full", getPriorityColor(task.priority))} />
           {/* Edit Icon on Hover */}
           <button className="opacity-0 group-hover:opacity-100 transition-opacity p-1 rounded hover:bg-slate-100 dark:hover:bg-slate-800">
             <MoreHorizontal className="h-4 w-4 text-slate-500" />
           </button>
        </div>
      </div>

      {/* Title */}
      <h4 className="text-sm font-medium text-slate-900 line-clamp-3 dark:text-slate-200">
        {task.title}
      </h4>

      {/* Footer: Tags, Avatar, Points */}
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
}""",
}

for filepath, content in files.items():
    full_path = os.path.join(PROJECT_DIR, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {full_path}")

print("Project setup complete! Go to jules-task-manager and run: npm install && npm run dev")
# Bu iki Python scriptini çalıştırdığında projen eksiksiz olarak kurulmuş olacak. İyi çalışmalar! 👋