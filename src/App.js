import React, { useState, useEffect, useMemo } from 'react';
import { BookOpen, CheckCircle, XCircle, Lightbulb, TrendingUp, Award } from 'lucide-react';

// --- Mock Data ---
const ALL_MODULES = {
  'js-basics': { id: 'js-basics', title: 'JavaScript Basics', content: 'Learn about variables, data types, and operators.', difficulty: 'Beginner', prerequisites: [] },
  'js-functions': { id: 'js-functions', title: 'Functions in JS', content: 'Understand function declarations, expressions, and arrow functions.', difficulty: 'Beginner', prerequisites: ['js-basics'] },
  'js-arrays': { id: 'js-arrays', title: 'Working with Arrays', content: 'Explore array methods like map, filter, and reduce.', difficulty: 'Intermediate', prerequisites: ['js-functions'] },
  'js-async': { id: 'js-async', title: 'Asynchronous JavaScript', content: 'Dive into Promises and async/await for handling async operations.', difficulty: 'Intermediate', prerequisites: ['js-functions'] },
  'react-intro': { id: 'react-intro', title: 'Introduction to React', content: 'Learn about components, JSX, and props.', difficulty: 'Intermediate', prerequisites: ['js-arrays'] },
  'react-hooks': { id: 'react-hooks', title: 'React Hooks', content: 'Master useState, useEffect, and other essential hooks.', difficulty: 'Advanced', prerequisites: ['react-intro'] },
};

const QUIZZES = {
  'js-basics': { questions: [{ q: 'What keyword declares a constant variable?', a: 'const' }], next: ['js-functions'] },
  'js-functions': { questions: [{ q: 'What is the new syntax for functions?', a: 'arrow' }], next: ['js-arrays', 'js-async'] },
  'js-arrays': { questions: [{ q: 'Which method creates a new array from a callback?', a: 'map' }], next: ['react-intro'] },
  'js-async': { questions: [{ q: 'What keyword is used to wait for a Promise?', a: 'await' }], next: ['react-intro'] },
  'react-intro': { questions: [{ q: 'What syntax extension is used in React?', a: 'jsx' }], next: ['react-hooks'] },
  'react-hooks': { questions: [{ q: 'Which hook manages state?', a: 'useState' }], next: [] },
};

// --- Main App Component ---
export default function App() {
  const [completedModules, setCompletedModules] = useState([]);
  const [activeModuleId, setActiveModuleId] = useState('js-basics');
  const [recommendedModules, setRecommendedModules] = useState([]);

  const activeModule = ALL_MODULES[activeModuleId];

  const availableModules = useMemo(() => {
    return Object.values(ALL_MODULES).filter(module => {
      if (completedModules.includes(module.id)) return false;
      return module.prerequisites.every(prereq => completedModules.includes(prereq));
    });
  }, [completedModules]);

  useEffect(() => {
    // Initial recommendation
    if (completedModules.length === 0) {
      setRecommendedModules(availableModules.filter(m => m.id === 'js-basics'));
    }
  }, [availableModules, completedModules.length]);

  const handleCompleteModule = (moduleId, quizPassed) => {
    const newCompleted = [...new Set([...completedModules, moduleId])];
    setCompletedModules(newCompleted);

    // --- Adaptive Recommendation Logic ---
    if (quizPassed) {
      const nextModuleIds = QUIZZES[moduleId].next;
      const newRecommendations = Object.values(ALL_MODULES).filter(m => nextModuleIds.includes(m.id) && !newCompleted.includes(m.id));
      setRecommendedModules(prev => [...newRecommendations, ...prev.filter(p => !nextModuleIds.includes(p.id))].slice(0, 3));
    } else {
      // If quiz failed, recommend the same module again or easier ones
      const failedModule = ALL_MODULES[moduleId];
      const prerequisites = Object.values(ALL_MODULES).filter(m => failedModule.prerequisites.includes(m.id));
      setRecommendedModules([failedModule, ...prerequisites]);
    }

    // Set next active module
    const nextAvailable = Object.values(ALL_MODULES).find(m => !newCompleted.includes(m.id) && m.prerequisites.every(p => newCompleted.includes(p)));
    setActiveModuleId(nextAvailable ? nextAvailable.id : null);
  };

  return (
    <div className="bg-slate-900 text-slate-200 font-sans min-h-screen antialiased">
      {/* Header */}
      <header className="bg-slate-800/70 backdrop-blur-sm border-b border-slate-700 p-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <BookOpen className="text-indigo-400" size={28} />
          <h1 className="text-2xl font-bold text-white">AdaptiveLearn</h1>
        </div>
        <div className="text-right">
            <p className="font-semibold">{completedModules.length} / {Object.keys(ALL_MODULES).length} Modules Completed</p>
            <div className="w-full bg-slate-700 rounded-full h-2.5 mt-1">
                <div className="bg-indigo-500 h-2.5 rounded-full" style={{ width: `${(completedModules.length / Object.keys(ALL_MODULES).length) * 100}%` }}></div>
            </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="p-4 md:p-8 grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2">
          {activeModule ? (
            <ModuleView module={activeModule} onComplete={handleCompleteModule} />
          ) : (
            <div className="bg-slate-800 rounded-xl p-8 text-center border border-slate-700">
              <Award size={64} className="mx-auto text-yellow-400 mb-4" />
              <h2 className="text-3xl font-bold text-white">Congratulations!</h2>
              <p className="text-slate-400 mt-2">You have completed all available modules. Well done!</p>
            </div>
          )}
        </div>
        
        <aside>
          <LearningPath 
            recommended={recommendedModules} 
            available={availableModules} 
            completed={completedModules}
            setActive={setActiveModuleId}
          />
        </aside>
      </main>
    </div>
  );
}

// --- Module View Component ---
function ModuleView({ module, onComplete }) {
  const [showQuiz, setShowQuiz] = useState(false);
  const quiz = QUIZZES[module.id];

  return (
    <div className="bg-slate-800 rounded-xl p-6 border border-slate-700">
      <span className={`inline-block px-3 py-1 text-xs font-semibold rounded-full mb-2 ${module.difficulty === 'Beginner' ? 'bg-green-500/20 text-green-300' : module.difficulty === 'Intermediate' ? 'bg-yellow-500/20 text-yellow-300' : 'bg-red-500/20 text-red-300'}`}>
        {module.difficulty}
      </span>
      <h2 className="text-3xl font-bold text-white mb-4">{module.title}</h2>
      <p className="text-slate-400 mb-6">{module.content}</p>
      
      {!showQuiz ? (
        <button onClick={() => setShowQuiz(true)} className="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded-lg transition-colors">
          Start Quiz
        </button>
      ) : (
        <QuizView quiz={quiz} onFinish={(passed) => {
          setShowQuiz(false);
          onComplete(module.id, passed);
        }} />
      )}
    </div>
  );
}

// --- Quiz View Component ---
function QuizView({ quiz, onFinish }) {
  const [answer, setAnswer] = useState('');
  const [submitted, setSubmitted] = useState(false);
  const isCorrect = answer.toLowerCase().includes(quiz.questions[0].a.toLowerCase());

  const handleSubmit = (e) => {
    e.preventDefault();
    setSubmitted(true);
    setTimeout(() => onFinish(isCorrect), 2000);
  };

  if (submitted) {
    return (
      <div className={`p-4 rounded-lg text-center ${isCorrect ? 'bg-green-500/20 text-green-300' : 'bg-red-500/20 text-red-300'}`}>
        {isCorrect ? <CheckCircle className="mx-auto mb-2" /> : <XCircle className="mx-auto mb-2" />}
        <p className="font-semibold">{isCorrect ? 'Correct! Moving to the next module.' : 'Not quite. Let\'s review.'}</p>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="bg-slate-700/50 p-4 rounded-lg">
      <p className="font-semibold mb-2">{quiz.questions[0].q}</p>
      <input 
        type="text" 
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
        className="w-full bg-slate-800 border border-slate-600 rounded-md p-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
        placeholder="Your answer..."
      />
      <button type="submit" className="mt-3 bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded-lg w-full transition-colors">
        Submit Answer
      </button>
    </form>
  );
}

// --- Learning Path Component ---
function LearningPath({ recommended, available, completed, setActive }) {
  const renderModule = (m, type) => {
    const isCompleted = completed.includes(m.id);
    const icon = {
      recommended: <Lightbulb size={16} className="text-yellow-400" />,
      available: <TrendingUp size={16} className="text-cyan-400" />,
    }[type];

    return (
      <div key={m.id} className="bg-slate-700/50 p-3 rounded-lg flex items-center justify-between">
        <div>
          <p className="font-semibold flex items-center gap-2">{icon} {m.title}</p>
          <p className="text-xs text-slate-400">{m.difficulty}</p>
        </div>
        {!isCompleted && (
          <button onClick={() => setActive(m.id)} className="text-sm text-indigo-400 hover:text-indigo-300 font-semibold">
            Start
          </button>
        )}
      </div>
    );
  };
  
  const uniqueRecommended = recommended.filter((r, i, self) => i === self.findIndex(t => t.id === r.id) && !completed.includes(r.id));
  const otherAvailable = available.filter(a => !uniqueRecommended.some(r => r.id === a.id));

  return (
    <div className="bg-slate-800 rounded-xl p-4 border border-slate-700">
      <h3 className="text-xl font-bold text-white mb-4">Your Learning Path</h3>
      <div className="space-y-3">
        {uniqueRecommended.length > 0 && (
          <div>
            <h4 className="text-sm font-semibold text-slate-400 mb-2">Recommended For You</h4>
            {uniqueRecommended.map(m => renderModule(m, 'recommended'))}
          </div>
        )}
        {otherAvailable.length > 0 && (
           <div>
            <h4 className="text-sm font-semibold text-slate-400 mb-2">Next Available Modules</h4>
            {otherAvailable.map(m => renderModule(m, 'available'))}
          </div>
        )}
        {completed.length > 0 && (
          <div>
            <h4 className="text-sm font-semibold text-slate-400 mb-2">Completed</h4>
            {completed.map(id => (
              <div key={id} className="p-3 rounded-lg flex items-center gap-2 text-slate-500">
                <CheckCircle size={16} className="text-green-500" />
                <p>{ALL_MODULES[id].title}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
