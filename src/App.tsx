import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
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

export default App;
