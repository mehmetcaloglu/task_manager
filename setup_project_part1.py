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

