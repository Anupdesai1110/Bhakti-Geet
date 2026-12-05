/* Local review toolbar only. Built to review/agentation.js, which is gitignored.
 * GitHub Pages never loads this file. See tools/preview_server.py. */
import React from 'react';
import { createRoot } from 'react-dom/client';
import { Agentation } from 'agentation';

const host = document.createElement('div');
host.id = 'agentation-root';
document.body.appendChild(host);
createRoot(host).render(React.createElement(Agentation));
