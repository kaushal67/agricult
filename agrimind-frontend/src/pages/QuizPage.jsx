/**
 * Quiz Page
 * Farmer learning quizzes by topic
 */

import React, { useState } from 'react';
import { FaCheckCircle, FaQuestionCircle } from 'react-icons/fa';
import agriMindAPI from '../services/api';
import '../styles/pages.css';

const QuizPage = () => {
  const [topic, setTopic] = useState('soil');
  const [count, setCount] = useState(5);
  const [quiz, setQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const generateQuiz = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setResult(null);
    setAnswers({});

    const response = await agriMindAPI.generateQuiz(topic, Number(count));
    setLoading(false);

    if (response.status === 'success') {
      setQuiz(response.data);
    } else {
      setError(response.message || 'Could not generate quiz.');
    }
  };

  const submitQuiz = async () => {
    if (!quiz?.questions?.length) return;
    setLoading(true);
    setError('');

    const normalizedAnswers = Object.fromEntries(
      Object.entries(answers).map(([questionId, optionIndex]) => [questionId, Number(optionIndex)])
    );
    const response = await agriMindAPI.checkQuiz(quiz.questions, normalizedAnswers);
    setLoading(false);

    if (response.status === 'success') {
      setResult(response.data);
    } else {
      setError(response.message || 'Could not check quiz.');
    }
  };

  return (
    <div className="page-container quiz-page">
      <div className="page-header">
        <h1>Farmer Learning Quiz</h1>
        <p>Practice agriculture topics with random questions and instant feedback</p>
      </div>

      <div className="quiz-panel">
        <form className="quiz-controls" onSubmit={generateQuiz}>
          <div className="form-group">
            <label htmlFor="topic">Topic</label>
            <select id="topic" value={topic} onChange={(e) => setTopic(e.target.value)}>
              <option value="soil">Soil Health</option>
              <option value="weather">Weather</option>
              <option value="irrigation">Irrigation</option>
              <option value="crop health">Crop Health</option>
              <option value="general">General Farming</option>
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="count">Questions</label>
            <input
              id="count"
              type="number"
              min="1"
              max="10"
              value={count}
              onChange={(e) => setCount(e.target.value)}
            />
          </div>
          <button type="submit" className="submit-btn" disabled={loading}>
            {loading ? 'Working...' : 'Generate Quiz'}
          </button>
        </form>

        {error && <div className="error-message">{error}</div>}

        {quiz && (
          <div className="quiz-card">
            <h2>
              <FaQuestionCircle /> {quiz.topic} Quiz
            </h2>
            {quiz.questions.map((question) => (
              <div className="quiz-question" key={question.id}>
                <h3>{question.id}. {question.question}</h3>
                <div className="quiz-options">
                  {question.options.map((option, index) => (
                    <label key={option} className="quiz-option">
                      <input
                        type="radio"
                        name={`question-${question.id}`}
                        value={index}
                        checked={answers[question.id] === index}
                        onChange={() => setAnswers((prev) => ({ ...prev, [question.id]: index }))}
                        disabled={Boolean(result)}
                      />
                      <span>{option}</span>
                    </label>
                  ))}
                </div>
                {result && (
                  <p className="quiz-explanation">
                    {result.results.find((item) => item.id === question.id)?.correct ? 'Correct. ' : 'Review this. '}
                    {question.explanation}
                  </p>
                )}
              </div>
            ))}

            {!result && (
              <button className="submit-btn" onClick={submitQuiz} disabled={loading}>
                Check Answers
              </button>
            )}

            {result && (
              <div className="quiz-score">
                <FaCheckCircle />
                Score: {result.score}/{result.total} ({result.percentage}%)
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default QuizPage;
