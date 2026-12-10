import parser from '@typescript-eslint/parser';
export default [
  {
    files: ['**/*.{ts,tsx,js,mjs,cjs}'],
    ignores: ['node_modules/**', 'dist/**', '.kitchen/**'],
    languageOptions: { parser },
    rules: {
      'no-debugger': 'error',
      'no-unreachable': 'error',
      'no-constant-condition': ['error', { checkLoops: false }],
      'no-unused-labels': 'error',
    },
  },
];
