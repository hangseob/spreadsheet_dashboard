# Contributing to KRW IRS Bootstrapping Dashboard

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- Node.js 18+
- Git
- Basic knowledge of Flask and React

### Setup Development Environment

1. **Clone the repository**
```bash
git clone <repository-url>
cd spreadsheet_dashboard
```

2. **Setup Backend**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
cd backend
python init_db.py
```

3. **Setup Frontend**
```bash
cd frontend
npm install
```

4. **Run Development Servers**
```bash
# Terminal 1: Backend
cd backend
python app.py

# Terminal 2: Frontend
cd frontend
npm start
```

---

## 📝 Development Guidelines

### Code Style

#### Python (Backend)
- Follow PEP 8 style guide
- Use type hints where appropriate
- Write docstrings for functions and classes
- Maximum line length: 100 characters

**Example:**
```python
def calculate_zero_rate(discount_factor: float, time_to_maturity: float) -> float:
    """
    Calculate zero rate from discount factor.
    
    Args:
        discount_factor: The discount factor
        time_to_maturity: Time to maturity in years
    
    Returns:
        Zero rate in decimal form
    """
    return -np.log(discount_factor) / time_to_maturity
```

#### JavaScript/React (Frontend)
- Use ES6+ syntax
- Functional components with hooks
- PropTypes or TypeScript for type checking
- 2 spaces for indentation

**Example:**
```javascript
const RateTable = ({ rates, onRateChange }) => {
  const [selectedRate, setSelectedRate] = useState(null);
  
  return (
    <div className="rate-table">
      {/* Component JSX */}
    </div>
  );
};
```

### Git Workflow

1. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**
- Write clean, documented code
- Add tests if applicable
- Update documentation

3. **Commit your changes**
```bash
git add .
git commit -m "feat: add new feature description"
```

**Commit Message Convention:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting)
- `refactor:` Code refactoring
- `test:` Adding tests
- `chore:` Maintenance tasks

4. **Push and create Pull Request**
```bash
git push origin feature/your-feature-name
```

---

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Manual Testing Checklist
- [ ] Backend API endpoints respond correctly
- [ ] Frontend loads without errors
- [ ] Spreadsheet accepts input and paste
- [ ] Bootstrap calculation produces correct results
- [ ] Charts display properly
- [ ] Responsive design works on mobile

---

## 📚 Documentation

### When to Update Documentation
- Adding new features
- Changing API endpoints
- Modifying configuration
- Fixing bugs that affect usage

### Documentation Files
- `README.md` - Project overview
- `QUICKSTART.md` - Quick start guide
- `USAGE_GUIDE.md` - Detailed usage
- `API_DOCUMENTATION.md` - API reference
- `CHANGELOG.md` - Version history

---

## 🐛 Reporting Bugs

### Before Reporting
1. Check if the bug has already been reported
2. Try to reproduce the bug
3. Gather relevant information

### Bug Report Template
```markdown
**Description:**
A clear description of the bug

**Steps to Reproduce:**
1. Go to '...'
2. Click on '...'
3. See error

**Expected Behavior:**
What you expected to happen

**Actual Behavior:**
What actually happened

**Environment:**
- OS: Windows 10
- Python: 3.12.7
- Browser: Chrome 120

**Screenshots:**
If applicable

**Additional Context:**
Any other relevant information
```

---

## 💡 Suggesting Features

### Feature Request Template
```markdown
**Feature Description:**
A clear description of the feature

**Use Case:**
Why is this feature needed?

**Proposed Solution:**
How should this feature work?

**Alternatives Considered:**
Other approaches you've thought about

**Additional Context:**
Any other relevant information
```

---

## 🔍 Code Review Process

### For Contributors
- Ensure all tests pass
- Update documentation
- Follow code style guidelines
- Respond to review comments

### For Reviewers
- Check code quality and style
- Verify functionality
- Suggest improvements
- Be constructive and respectful

---

## 📦 Release Process

### Version Bumping
1. Update version in relevant files
2. Update CHANGELOG.md
3. Create git tag
4. Build and test
5. Deploy

### Semantic Versioning
- **Major (X.0.0)**: Breaking changes
- **Minor (0.X.0)**: New features (backward compatible)
- **Patch (0.0.X)**: Bug fixes

---

## 🎯 Priority Areas

### High Priority
- [ ] Add unit tests for backend
- [ ] Add integration tests
- [ ] Improve error handling
- [ ] Add input validation

### Medium Priority
- [ ] Support multiple currencies
- [ ] Add data export functionality
- [ ] Implement caching
- [ ] Add logging

### Low Priority
- [ ] Dark mode
- [ ] Keyboard shortcuts
- [ ] Internationalization
- [ ] Mobile app

---

## 🤝 Community

### Communication Channels
- GitHub Issues - Bug reports and feature requests
- GitHub Discussions - General questions and ideas
- Pull Requests - Code contributions

### Code of Conduct
- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Follow project guidelines

---

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the same license as the project.

---

## ❓ Questions?

If you have questions about contributing, please:
1. Check existing documentation
2. Search closed issues
3. Open a new issue with the "question" label

Thank you for contributing! 🎉

