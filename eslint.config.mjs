import js from '@eslint/js';
import globals from 'globals';

export default [
  { ignores: ['public/', 'resources/', 'static/js/'] },
  js.configs.recommended,
  {
    files: ['assets/js/**/*.js'],
    languageOptions: { globals: globals.browser, sourceType: 'module' },
  },
  {
    files: ['*.mjs', 'scripts/**/*.mjs'],
    languageOptions: { globals: globals.node, sourceType: 'module' },
  },
];
