import React, { useState, useEffect } from 'react';
import Form from './components/Form';
import Dashboard from './components/Dashboard';
import axios from 'axios';

function App() {
	const [history, setHistory] = useState([]);
	useEffect(() => {
		axios.get('/history').then(res => setHistory(res.data));
	}, []);
	const handleResult = result => setHistory(h => [...h, result]);
	return (
		<div className="max-w-2xl mx-auto p-4">
			<h1 className="text-2xl font-bold mb-6">SmartPack AI</h1>
			<Form onResult={handleResult} />
			<Dashboard history={history} />
		</div>
	);
}
export default App;
