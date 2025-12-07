import { useState } from 'react';
import { motion } from 'framer-motion';

export default function ProblemList({ problems, onProblemClick }) {
  const [searchTerm, setSearchTerm] = useState('');

  const filteredProblems = problems.filter(problem =>
    problem.title?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    problem.title_en?.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const difficultyColors = {
    easy: 'bg-green-100 text-green-800 border-green-300',
    medium: 'bg-yellow-100 text-yellow-800 border-yellow-300',
    hard: 'bg-red-100 text-red-800 border-red-300',
  };

  return (
    <div>
      <div className="mb-6">
        <input
          type="text"
          placeholder="ಸಮಸ್ಯೆಯನ್ನು ಹುಡುಕಿ..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {filteredProblems.map((problem, idx) => (
          <motion.div
            key={problem.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: idx * 0.05 }}
            whileHover={{ scale: 1.02 }}
            className={`border-2 rounded-lg p-4 cursor-pointer hover:shadow-lg transition-shadow ${
              difficultyColors[problem.difficulty] || difficultyColors.easy
            }`}
            onClick={() => onProblemClick(problem.id)}
          >
            <div className="flex items-start justify-between mb-2">
              <h3 className="font-semibold text-lg flex-1">
                {problem.title || problem.title_en}
              </h3>
              <span className={`px-2 py-1 rounded text-xs font-semibold ml-2 ${
                problem.difficulty === 'easy' ? 'bg-green-200' :
                problem.difficulty === 'medium' ? 'bg-yellow-200' :
                'bg-red-200'
              }`}>
                {problem.difficulty === 'easy' ? 'ಸುಲಭ' :
                 problem.difficulty === 'medium' ? 'ಮಧ್ಯಮ' : 'ಕಠಿಣ'}
              </span>
            </div>
            
            {problem.description && (
              <p className="text-sm text-gray-700 mt-2 line-clamp-2">
                {problem.description}
              </p>
            )}

            {problem.concepts && problem.concepts.length > 0 && (
              <div className="flex flex-wrap gap-1 mt-3">
                {problem.concepts.slice(0, 2).map((concept, idx) => (
                  <span
                    key={idx}
                    className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded"
                  >
                    {concept}
                  </span>
                ))}
              </div>
            )}
          </motion.div>
        ))}
      </div>

      {filteredProblems.length === 0 && (
        <div className="text-center py-12 text-gray-500">
          <p>ಸಮಸ್ಯೆಗಳು ಕಂಡುಬಂದಿಲ್ಲ</p>
        </div>
      )}
    </div>
  );
}

