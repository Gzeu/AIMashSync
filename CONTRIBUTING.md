# Contributing to AIMashSync

We love your input! We want to make contributing to AIMashSync as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features
- Becoming a maintainer

## Development Process

We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## Pull Requests

Pull requests are the best way to propose changes to the codebase. We actively welcome your pull requests:

1. Fork the repo and create your branch from `main`
2. If you've added code that should be tested, add tests
3. If you've changed APIs, update the documentation
4. Ensure the test suite passes
5. Make sure your code lints
6. Issue that pull request!

## Development Setup

### Prerequisites

- Python 3.9+
- Node.js 18+
- Docker & Docker Compose
- Git

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/Gzeu/AIMashSync.git
   cd AIMashSync
   ```

2. **Setup Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Setup Node.js dependencies**
   ```bash
   npm install
   ```

4. **Setup environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Start services with Docker**
   ```bash
   docker-compose up -d db qdrant redis
   ```

6. **Run the application**
   ```bash
   # Backend
   python src/main.py
   
   # Frontend (in another terminal)
   npm run dev
   ```

### Running Tests

```bash
# Python tests
pytest tests/ --cov=src

# Frontend tests
npm test

# Lint code
flake8 src
mypy src
npm run lint
```

## Coding Standards

### Python

- Follow PEP 8 style guidelines
- Use type hints for all functions
- Write docstrings for all public functions and classes
- Maximum line length: 127 characters
- Use `black` for code formatting
- Use `flake8` for linting
- Use `mypy` for type checking

### TypeScript/React

- Use TypeScript for all React components
- Follow React hooks patterns
- Use functional components over class components
- Use ESLint configuration provided
- Format code with Prettier

### Commit Messages

Use conventional commit format:

- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation changes
- `style:` for formatting changes
- `refactor:` for code refactoring
- `test:` for adding tests
- `chore:` for maintenance tasks

Example: `feat: add semantic search integration with Khoj`

## Architecture Guidelines

### Backend Structure

```
src/
├── agents/          # AI agent integrations
├── workflows/       # Automation workflow managers
├── utils/          # Shared utilities
├── models/         # Data models
├── api/            # API endpoints
└── main.py         # Application entry point
```

### Integration Patterns

1. **Agent Pattern**: All AI services should implement a common interface
2. **Workflow Pattern**: Automation should be configurable and composable
3. **Plugin Architecture**: New integrations should be pluggable
4. **Async First**: Use async/await for all I/O operations

## Adding New Integrations

### Adding a New AI Agent

1. Create a new file in `src/agents/`
2. Implement the base agent interface
3. Add configuration options to `src/utils/config.py`
4. Add API endpoints in `src/main.py`
5. Write tests in `tests/agents/`
6. Update documentation

### Adding a New Workflow Provider

1. Create a new file in `src/workflows/`
2. Implement the workflow manager interface
3. Add configuration and credentials handling
4. Add API endpoints for workflow operations
5. Create example workflows in `examples/`
6. Write comprehensive tests

## Documentation

- Update README.md for major changes
- Add inline code comments for complex logic
- Update API documentation for endpoint changes
- Add examples for new features
- Update architecture documentation for structural changes

## Issue and Bug Reports

Great Bug Reports tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

## Feature Requests

We track feature requests as GitHub issues. When creating a feature request:

- Use a clear and descriptive title
- Provide a detailed description of the proposed feature
- Explain why this feature would be useful
- Include mockups or examples if applicable
- Consider the scope and complexity

## Release Process

1. Version bumping follows [semantic versioning](https://semver.org/)
2. Releases are created from the `main` branch
3. All tests must pass before release
4. Release notes are generated automatically from commit messages
5. Docker images are built and pushed automatically

## Community

- Join our [Discord](https://discord.gg/aimashsync) for discussions
- Follow us on [Twitter](https://twitter.com/aimashsync) for updates
- Check out our [blog](https://blog.aimashsync.com) for tutorials

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Don't hesitate to reach out if you have questions about contributing. You can:

- Open an issue for discussion
- Join our Discord community
- Email us at contribute@aimashsync.com

Thanks for contributing! 🚀