# Deploying Member Tracker to Vercel

## Quick Deploy

1. **Install Vercel CLI** (if not already installed):
   ```bash
   npm i -g vercel
   ```

2. **Navigate to the member_tracker directory**:
   ```bash
   cd member_tracker
   ```

3. **Deploy to Vercel**:
   ```bash
   vercel
   ```
   
   Follow the prompts to link/create your project.

4. **For production deployment**:
   ```bash
   vercel --prod
   ```

## Important Notes

### Database Limitations
⚠️ **SQLite on Vercel is ephemeral** - data will be lost when:
- The serverless function container is recycled
- You redeploy the application
- After periods of inactivity

### Recommended: Use a Cloud Database
For production use, consider switching to:
- **Vercel Postgres** (recommended for Vercel)
- **Supabase** (free tier available)
- **PlanetScale** (MySQL-compatible)
- **Neon** (PostgreSQL)

### Current Setup
The app uses SQLite stored in `/tmp` directory, which works for:
- ✅ Testing/demos
- ✅ Short-term data storage
- ❌ Production with persistent data needs

## Project Structure for Vercel

```
member_tracker/
├── api/
│   └── index.py          # Vercel serverless handler
├── templates/            # Jinja2 templates
├── static/              # Static files
├── vercel.json          # Vercel configuration
├── requirements.txt     # Python dependencies
└── ...                  # Other app files
```

## Environment Variables

If you add environment variables (e.g., for a cloud database), set them in:
- Vercel Dashboard → Your Project → Settings → Environment Variables
- Or via CLI: `vercel env add DATABASE_URL`

## Troubleshooting

- **Import errors**: Make sure all dependencies are in `requirements.txt`
- **Database errors**: Check that `/tmp` is writable (it should be by default)
- **Template errors**: Ensure `templates/` directory is included in deployment
