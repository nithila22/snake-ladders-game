import React from 'react';
import { useParams } from 'react-router-dom';
import { CheckSquare } from 'lucide-react';

const GameRoomPage = () => {
  const { id } = useParams();
  return (
    <div>
      <h1 className="text-2xl font-semibold text-slate-900 dark:text-white mb-4">Game Room #{id}</h1>
      <div className="bg-white dark:bg-slate-800 rounded-xl p-6 border border-slate-100 dark:border-slate-700">
        <p className="text-slate-500 dark:text-slate-400">Game interface would be rendered here.</p>
        <div className="mt-4 flex items-center gap-2">
          <CheckSquare size={20} className="text-indigo-600" />
          <span className="text-indigo-600">Waiting for players...</span>
        </div>
      </div>
    </div>
  );
};

export default GameRoomPage;
