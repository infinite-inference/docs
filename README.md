# Voice Infra docs

Source of [docs.miraiminds.co](https://docs.miraiminds.co), the documentation for [Voice Infra by Mirai Minds](https://voice.miraiminds.co): AI phone agents, text to speech, speech to text and language model APIs for 10 Indian languages.

- [Quickstart](https://docs.miraiminds.co/v2/quickstart)
- [Use it from Claude or ChatGPT](https://docs.miraiminds.co/connect-claude-chatgpt)
- [Pricing](https://voice.miraiminds.co/pricing)

## Documentation Structure

- **Getting Started** - Overview, campaign management, and FAQ
- **Guides** - Detailed tutorials for specific use cases
- **Integrations** - Setup instructions for connecting your tools
- **Use Cases** - Industry-specific applications
- **API Reference** - Developer documentation and endpoints

## Local Development

Install the [Mintlify CLI](https://www.npmjs.com/package/mint) to preview documentation changes locally:

```bash
npm i -g mint
```

Run the following command at the root of your documentation:

```bash
mint dev
```

View your local preview at `http://localhost:3000`.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines on contributing to this documentation.

## Publishing Changes

Changes are automatically deployed to production when pushed to the main branch via our GitHub integration.

The Mintlify GitHub App must be installed on the organization that owns this repository. Start the install from the Mintlify dashboard, because an install started on GitHub does not link the two accounts. The Git settings in the Mintlify dashboard must point at this repository's `main` branch. Moving the repository to another organization breaks both.

After a merge, check that a new entry appears under **Deployments** on GitHub. If there is none, the site is still serving the previous version.

## Support

For questions or assistance:

- Email: [help@miraiminds.co](mailto:help@miraiminds.co?subject=Help%20with%20Voice%20Infra)
- Discord: [Join our community](https://discord.gg/T2pMwq5RVg)
- Book a call: [cal.com/sneh-mehta/15min](https://cal.com/sneh-mehta/15min)

## License

See [LICENSE](./LICENSE) for details.
