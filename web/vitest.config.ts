import { configDefaults, defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'node',
    exclude: [...configDefaults.exclude, 'tests/e2e/**', 'tests/a11y/**', 'tests/book/**'],
    include: [
      'src/**/*.test.{js,ts}',
      'src/**/*.spec.{js,ts}',
      'tests/**/*.test.{js,ts}',
      'tests/**/*.spec.{js,ts}',
    ],
  },
});
