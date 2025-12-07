# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

**Backend:**
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
cd ..
```

### Step 2: Set Up Environment

Create `.env` file:
```bash
GOOGLE_API_KEY=your_google_api_key_here
```

Get your API key from: https://makersuite.google.com/app/apikey

### Step 3: Initialize Database

```bash
python init_database.py
```

This creates:
- 6 core concepts
- 400 problems (150 easy, 200 medium, 50 hard)

### Step 4: Start the Application

**Terminal 1 - Backend:**
```bash
python app.py
```
Backend runs on: http://localhost:5000

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```
Frontend runs on: http://localhost:3000

### Step 5: Use the Platform

1. **Browse Concepts**: Click "ಶಿಫಾರಸುಗಳು" (Recommendations)
2. **Select Concept**: Click any concept card
3. **Watch Video**: Video explanation in Kannada
4. **Practice**: Solve 10-20 practice problems
5. **Browse Problems**: Click "ಸಮಸ್ಯೆಗಳು" (Problems)
6. **View Solutions**: See brute force, medium, and optimal solutions
7. **Audio Chat**: Click microphone icon for voice chat

## 🎯 Key Features to Try

### Concept Learning
- Select "ಸರಣಿಗಳು" (Arrays) concept
- Watch the Kannada explanation video
- Practice with provided problems

### Problem Solving
- Filter problems by difficulty
- Click on "ಎರಡು ಮೊತ್ತ" (Two Sum)
- View all three solution approaches
- Click on required concepts to learn them

### Audio Chat
- Click the microphone button (bottom right)
- Record a question in Kannada
- Get audio response
- Try: "ಸರಣಿ ಎಂದರೇನು?" (What is an array?)

## 🐛 Troubleshooting

### Backend won't start
- Check Python version: `python --version` (need 3.8+)
- Check virtual environment is activated
- Verify `GOOGLE_API_KEY` is set

### Frontend won't start
- Check Node version: `node --version` (need 16+)
- Delete `node_modules` and run `npm install` again

### Database errors
```bash
rm database/learning.db
python init_database.py
```

### API errors
- Verify Google API key is valid
- Check API quotas
- Ensure internet connection

## 📚 Next Steps

1. **Explore Concepts**: Try different concepts
2. **Solve Problems**: Work through problems by difficulty
3. **Use Audio Chat**: Ask questions about concepts
4. **Generate Videos**: Request videos for any concept

## 💡 Tips

- Start with easy problems to build confidence
- Use audio chat for quick clarifications
- Watch concept videos before solving problems
- Compare different solution approaches
- Learn concepts before attempting hard problems

## 🎓 Learning Path

1. **Beginner**: Start with Arrays and Strings concepts
2. **Intermediate**: Move to Linked Lists and Trees
3. **Advanced**: Tackle Graphs and Dynamic Programming
4. **Practice**: Solve problems in each category
5. **Master**: Understand all three solution approaches

Happy Learning! 🎉

