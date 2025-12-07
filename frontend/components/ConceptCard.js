import { motion } from 'framer-motion';

export default function ConceptCard({ concept, onClick }) {
  const difficultyColors = {
    easy: 'bg-green-100 text-green-800',
    medium: 'bg-yellow-100 text-yellow-800',
    hard: 'bg-red-100 text-red-800',
  };

  return (
    <motion.div
      whileHover={{ scale: 1.05 }}
      whileTap={{ scale: 0.95 }}
      className="bg-white rounded-lg shadow-md p-6 cursor-pointer hover:shadow-lg transition-shadow"
      onClick={onClick}
    >
      <div className="flex items-start justify-between mb-4">
        <h3 className="text-xl font-bold text-gray-800">
          {concept.name || concept.name_kannada}
        </h3>
        <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
          difficultyColors[concept.difficulty] || difficultyColors.easy
        }`}>
          {concept.difficulty === 'easy' ? 'ಸುಲಭ' : 
           concept.difficulty === 'medium' ? 'ಮಧ್ಯಮ' : 'ಕಠಿಣ'}
        </span>
      </div>
      
      <p className="text-gray-600 mb-4">
        {concept.description || concept.description_kannada}
      </p>
      
      <div className="flex flex-wrap gap-2">
        {concept.tags && concept.tags.slice(0, 3).map((tag, idx) => (
          <span
            key={idx}
            className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded"
          >
            {tag}
          </span>
        ))}
      </div>
    </motion.div>
  );
}

