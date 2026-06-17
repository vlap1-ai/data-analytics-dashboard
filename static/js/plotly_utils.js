function renderCorrelation(targetId, columns, matrix) {
  const z = matrix;
  const data = [{
    z: z,
    x: columns,
    y: columns,
    type: 'heatmap',
    colorscale: 'Viridis'
  }];
  const layout = {margin:{t:30,b:30,l:30,r:30},paper_bgcolor:'rgba(0,0,0,0)',plot_bgcolor:'rgba(0,0,0,0)'};
  Plotly.newPlot(targetId, data, layout, {responsive:true});
}
