# Learn Japanese from Indian languages

Japanese and most Indian languages share the subject-object-verb order and many grammatical habits. This site teaches Japanese by lining it up with Hindi and Bengali, so you can follow anime without subtitles.

**Read it here:** <https://ghost---shadow.github.io/learn-japanese-from-indian-languages/>

## Development

Needs Node.js 22.13 or newer. Hugo and Dart Sass are installed by npm.

```sh
npm ci
npm start        # local server with live reload
npm test         # lint scripts, styles and Markdown
npm run build    # production build into public/
```

Lessons are Markdown files in `content/docs/`. Colour-matched examples use `<pre class="word-highlighter">`, where words marked `#1{...}`, `#2{...}` and so on get the same colour in every language.

## Publishing

Pushing a tag that starts with `v` builds the site and deploys it to GitHub Pages.

```sh
git tag v1.0.1
git push origin v1.0.1
```

## Contributing

Translations into more Indian languages and corrections to the existing ones are welcome. Open an issue or a pull request.

The theme is based on [Doks](https://getdoks.org/).
