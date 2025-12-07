import { useState, useEffect } from 'react';
import axios from 'axios';
import ConceptCard from '../components/ConceptCard';
import ProblemList from '../components/ProblemList';
import AudioChat from '../components/AudioChat';
import VideoPlayer from '../components/VideoPlayer';

// API base URL - Next.js rewrite handles port automatically
const API_BASE = '/api';

export default function Home() {
  const [view, setView] = useState('recommendations'); // recommendations, problems, concept, problem-detail
  const [recommendations, setRecommendations] = useState([]);
  const [problems, setProblems] = useState([]);
  const [selectedConcept, setSelectedConcept] = useState(null);
  const [selectedProblem, setSelectedProblem] = useState(null);
  const [loading, setLoading] = useState(false);
  const [difficultyFilter, setDifficultyFilter] = useState('all');

  useEffect(() => {
    loadRecommendations();
  }, []);

  const loadRecommendations = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_BASE}/recommendations`);
      setRecommendations(response.data.recommendations || []);
    } catch (error) {
      console.error('Error loading recommendations:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadProblems = async (difficulty = 'all') => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_BASE}/problems`, {
        params: { difficulty, per_page: 400 }
      });
      setProblems(response.data.problems || []);
    } catch (error) {
      console.error('Error loading problems:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleConceptSelect = async (conceptId) => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_BASE}/concept/${conceptId}`);
      setSelectedConcept(response.data);
      setView('concept');
    } catch (error) {
      console.error('Error loading concept:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleProblemSelect = async (problemId) => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_BASE}/problem/${problemId}`);
      setSelectedProblem(response.data);
      setView('problem-detail');
    } catch (error) {
      console.error('Error loading problem:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleLearnConcept = async (conceptId) => {
    await handleConceptSelect(conceptId);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-black text-white py-4 px-6">
        <div className="max-w-7xl mx-auto flex justify-between items-center">
          <h1 className="text-2xl font-bold">ಕನ್ನಡ ಕಲಿಕೆ ವೇದಿಕೆ</h1>
          <nav className="flex gap-4">
            <button
              onClick={() => { setView('recommendations'); loadRecommendations(); }}
              className="px-4 py-2 hover:bg-gray-800 rounded"
            >
              ಶಿಫಾರಸುಗಳು
            </button>
            <button
              onClick={() => { setView('problems'); loadProblems(difficultyFilter); }}
              className="px-4 py-2 hover:bg-gray-800 rounded"
            >
              ಸಮಸ್ಯೆಗಳು
            </button>
          </nav>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        {loading && (
          <div className="text-center py-8">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
            <p className="mt-4 text-gray-600">ಲೋಡ್ ಆಗುತ್ತಿದೆ...</p>
          </div>
        )}

        {view === 'recommendations' && !loading && (
          <div>
            <h2 className="text-3xl font-bold mb-6 text-center">ವಿಷಯಗಳ ಆಯ್ಕೆ</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {recommendations.map((concept) => (
                <ConceptCard
                  key={concept.id}
                  concept={concept}
                  onClick={() => handleConceptSelect(concept.id)}
                />
              ))}
            </div>
          </div>
        )}

        {view === 'problems' && !loading && (
          <div>
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-3xl font-bold">ಸಮಸ್ಯೆಗಳು</h2>
              <div className="flex gap-2">
                <button
                  onClick={() => { setDifficultyFilter('all'); loadProblems('all'); }}
                  className={`px-4 py-2 rounded ${difficultyFilter === 'all' ? 'bg-blue-600 text-white' : 'bg-white'}`}
                >
                  ಎಲ್ಲಾ
                </button>
                <button
                  onClick={() => { setDifficultyFilter('easy'); loadProblems('easy'); }}
                  className={`px-4 py-2 rounded ${difficultyFilter === 'easy' ? 'bg-green-600 text-white' : 'bg-white'}`}
                >
                  ಸುಲಭ
                </button>
                <button
                  onClick={() => { setDifficultyFilter('medium'); loadProblems('medium'); }}
                  className={`px-4 py-2 rounded ${difficultyFilter === 'medium' ? 'bg-yellow-600 text-white' : 'bg-white'}`}
                >
                  ಮಧ್ಯಮ
                </button>
                <button
                  onClick={() => { setDifficultyFilter('hard'); loadProblems('hard'); }}
                  className={`px-4 py-2 rounded ${difficultyFilter === 'hard' ? 'bg-red-600 text-white' : 'bg-white'}`}
                >
                  ಕಠಿಣ
                </button>
              </div>
            </div>
            <ProblemList
              problems={problems}
              onProblemClick={handleProblemSelect}
            />
          </div>
        )}

        {view === 'concept' && selectedConcept && !loading && (
          <ConceptDetailView
            concept={selectedConcept}
            onBack={() => setView('recommendations')}
            onLearnConcept={handleLearnConcept}
          />
        )}

        {view === 'problem-detail' && selectedProblem && !loading && (
          <ProblemDetailView
            problem={selectedProblem}
            onBack={() => setView('problems')}
            onLearnConcept={handleLearnConcept}
          />
        )}
      </main>

      {/* Audio Chat - Fixed Position */}
      <AudioChat />
    </div>
  );
}

function ConceptDetailView({ concept, onBack, onLearnConcept }) {
  return (
    <div className="space-y-6">
      <button
        onClick={onBack}
        className="text-blue-600 hover:text-blue-800 mb-4"
      >
        ← ಹಿಂದೆ
      </button>

      <div className="bg-white rounded-lg shadow-lg p-6">
        <h2 className="text-3xl font-bold mb-4">{concept.concept?.name || concept.concept?.name_kannada}</h2>
        
        {concept.video_url && (
          <div className="mb-6">
            <VideoPlayer url={concept.video_url} />
          </div>
        )}

        <div className="prose max-w-none mb-6">
          <h3 className="text-xl font-semibold mb-2">ವಿವರಣೆ</h3>
          <p className="text-gray-700 whitespace-pre-wrap">
            {concept.concept?.explanation || concept.concept?.description || concept.concept?.ai_explanation}
          </p>
        </div>

        {concept.problems && concept.problems.length > 0 && (
          <div className="mt-8">
            <h3 className="text-2xl font-bold mb-4">ಅಭ್ಯಾಸ ಸಮಸ್ಯೆಗಳು ({concept.problems.length})</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {concept.problems.map((problem, idx) => (
                <div
                  key={idx}
                  className="border rounded-lg p-4 hover:shadow-md cursor-pointer"
                  onClick={() => onLearnConcept && onLearnConcept(problem.id)}
                >
                  <h4 className="font-semibold">{problem.title}</h4>
                  <p className="text-sm text-gray-600 mt-2">{problem.description}</p>
                  <span className={`inline-block mt-2 px-2 py-1 rounded text-xs ${
                    problem.difficulty === 'easy' ? 'bg-green-100 text-green-800' :
                    problem.difficulty === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                    'bg-red-100 text-red-800'
                  }`}>
                    {problem.difficulty === 'easy' ? 'ಸುಲಭ' : problem.difficulty === 'medium' ? 'ಮಧ್ಯಮ' : 'ಕಠಿಣ'}
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function ProblemDetailView({ problem, onBack, onLearnConcept }) {
  const [activeSolution, setActiveSolution] = useState('brute_force');

  return (
    <div className="space-y-6">
      <button
        onClick={onBack}
        className="text-blue-600 hover:text-blue-800 mb-4"
      >
        ← ಹಿಂದೆ
      </button>

      <div className="bg-white rounded-lg shadow-lg p-6">
        <h2 className="text-3xl font-bold mb-4">{problem.problem?.title}</h2>
        
        <div className="mb-6">
          <h3 className="text-xl font-semibold mb-2">ವಿವರಣೆ</h3>
          <p className="text-gray-700 whitespace-pre-wrap">
            {problem.problem?.description}
          </p>
        </div>

        {problem.required_concepts && problem.required_concepts.length > 0 && (
          <div className="mb-6">
            <h3 className="text-xl font-semibold mb-2">ಅಗತ್ಯವಾದ ವಿಷಯಗಳು</h3>
            <div className="flex flex-wrap gap-2">
              {problem.required_concepts.map((concept, idx) => (
                <button
                  key={idx}
                  onClick={() => onLearnConcept && onLearnConcept(concept.id)}
                  className="px-4 py-2 bg-blue-100 text-blue-800 rounded hover:bg-blue-200"
                >
                  {concept.name}
                </button>
              ))}
            </div>
          </div>
        )}

        {problem.solutions && (
          <div className="mt-8">
            <h3 className="text-2xl font-bold mb-4">ಪರಿಹಾರಗಳು</h3>
            
            <div className="flex gap-2 mb-4">
              <button
                onClick={() => setActiveSolution('brute_force')}
                className={`px-4 py-2 rounded ${
                  activeSolution === 'brute_force' ? 'bg-red-600 text-white' : 'bg-gray-200'
                }`}
              >
                ಬ್ರೂಟ್ ಫೋರ್ಸ್
              </button>
              <button
                onClick={() => setActiveSolution('medium')}
                className={`px-4 py-2 rounded ${
                  activeSolution === 'medium' ? 'bg-yellow-600 text-white' : 'bg-gray-200'
                }`}
              >
                ಮಧ್ಯಮ
              </button>
              <button
                onClick={() => setActiveSolution('optimal')}
                className={`px-4 py-2 rounded ${
                  activeSolution === 'optimal' ? 'bg-green-600 text-white' : 'bg-gray-200'
                }`}
              >
                ಆಪ್ಟಿಮಲ್
              </button>
            </div>

            {problem.solutions[activeSolution] && (
              <div className="bg-gray-50 rounded-lg p-6">
                <h4 className="text-xl font-semibold mb-2">
                  {problem.solutions[activeSolution].title}
                </h4>
                <p className="text-gray-700 mb-4 whitespace-pre-wrap">
                  {problem.solutions[activeSolution].explanation}
                </p>
                
                <div className="mb-4">
                  <p className="text-sm text-gray-600">
                    <strong>ಸಮಯ ಸಂಕೀರ್ಣತೆ:</strong> {problem.solutions[activeSolution].time_complexity}
                  </p>
                  <p className="text-sm text-gray-600">
                    <strong>ಸ್ಥಳ ಸಂಕೀರ್ಣತೆ:</strong> {problem.solutions[activeSolution].space_complexity}
                  </p>
                </div>

                <pre className="bg-gray-900 text-green-400 p-4 rounded overflow-x-auto">
                  <code>{problem.solutions[activeSolution].code}</code>
                </pre>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

