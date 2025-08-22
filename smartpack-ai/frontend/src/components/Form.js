import React, { useState } from 'react';
import axios from 'axios';

export default function Form({ onResult }) {
	const [form, setForm] = useState({ length: '', width: '', height: '', weight: '' });
	const handleChange = e => setForm({ ...form, [e.target.name]: e.target.value });
	const handleSubmit = async e => {
		e.preventDefault();
		const res = await axios.post('/predict', form);
		onResult(res.data);
	};
	return (
		<form onSubmit={handleSubmit} className="space-y-4">
			{['length', 'width', 'height', 'weight'].map(f => (
				<input key={f} name={f} value={form[f]} onChange={handleChange} placeholder={f} className="border p-2" />
			))}
			<button type="submit" className="bg-blue-500 text-white px-4 py-2">Predict</button>
		</form>
	);
}
