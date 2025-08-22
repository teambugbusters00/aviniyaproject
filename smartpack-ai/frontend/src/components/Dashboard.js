import React from 'react';
import ChartComponent from './ChartComponent';

export default function Dashboard({ history }) {
	return (
		<div>
			<h2 className="text-xl font-bold mb-4">History</h2>
			<table className="min-w-full border mb-6">
				<thead>
					<tr>
						<th>Length</th><th>Width</th><th>Height</th><th>Weight</th><th>Prediction</th><th>CO₂ Saved</th>
					</tr>
				</thead>
				<tbody>
					{history.map((item, i) => (
						<tr key={i}>
							<td>{item.length}</td><td>{item.width}</td><td>{item.height}</td><td>{item.weight}</td><td>{item.prediction}</td><td>{item.co2_saved}</td>
						</tr>
					))}
				</tbody>
			</table>
			<ChartComponent data={history} />
		</div>
	);
}
