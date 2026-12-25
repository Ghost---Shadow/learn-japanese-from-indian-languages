// Runs Hugo with the native Dart Sass compiler from node_modules on the PATH.
// Hugo cannot drive the JavaScript `sass` wrapper that npm puts in node_modules/.bin.
// Dart Sass is held at 1.x because Bootstrap 5.3 does not compile with 2.x.
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const platformPackage = `sass-embedded-${process.platform}-${process.arch}`;
const dartSass = path.join(path.dirname(require.resolve(`${platformPackage}/package.json`)), 'dart-sass');
const hugoCli = fileURLToPath(new URL('cli.mjs', import.meta.resolve('hugo-extended')));

const env = { ...process.env };
const pathKey = Object.keys(env).find((key) => key.toUpperCase() === 'PATH') ?? 'PATH';
env[pathKey] = `${dartSass}${path.delimiter}${env[pathKey]}`;

spawn(process.execPath, [hugoCli, ...process.argv.slice(2)], { stdio: 'inherit', env })
  .on('exit', (code) => process.exit(code ?? 1));
