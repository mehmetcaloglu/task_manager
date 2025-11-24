import type { Task, User, Project, Sprint } from '../types';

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
];

