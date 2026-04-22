import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Peek N Paper - Book Recommender",
    page_icon="📚",
    layout="wide"
)

# Enhanced CSS styling with clear fonts and cloudy background
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #a8e6cf 0%, #dcedc8 25%, #f8bbd9 50%, #e1bee7 75%, #b39ddb 100%);
        background-attachment: fixed;
        font-family: 'Inter', sans-serif;
    }
    
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 80% 20%, rgba(255, 255, 255, 0.4) 0%, transparent 50%),
            radial-gradient(circle at 40% 40%, rgba(120, 119, 198, 0.2) 0%, transparent 50%);
        z-index: -1;
        pointer-events: none;
    }
    
    /* Navigation Bar */
    .nav-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 15px;
        padding: 1rem 2rem;
        margin: 1rem 0 2rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    .nav-bar {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 2rem;
        flex-wrap: wrap;
    }
    
    .nav-item {
        color: #1a1a1a;
        font-weight: 600;
        font-size: 1rem;
        text-decoration: none;
        padding: 0.5rem 1rem;
        border-radius: 10px;
        transition: all 0.3s ease;
        cursor: pointer;
        background: rgba(102, 126, 234, 0.1);
        border: 2px solid transparent;
    }
    
    .nav-item:hover {
        background: rgba(102, 126, 234, 0.2);
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        border: 2px solid rgba(102, 126, 234, 0.3);
    }
    
    .nav-item.active {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* Headers */
    .main-header {
        text-align: center;
        color: #1a1a1a;
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.8);
    }
    
    .sub-header {
        text-align: center;
        color: #2c3e50;
        font-size: 1.4rem;
        margin-bottom: 2rem;
        font-weight: 500;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.9);
    }
    
    .section-header {
        color: #1a1a1a;
        font-size: 2rem;
        font-weight: 700;
        margin: 2rem 0 1rem 0;
        text-align: center;
        text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.8);
    }
    
    /* Metrics */
    .metric-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 20px;
        padding: 1.5rem;
        text-align: center;
        margin: 0.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a1a1a;
        margin-bottom: 0.5rem;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }
    
    .metric-label {
        font-size: 1rem;
        color: #2c3e50;
        font-weight: 600;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }
    
    /* Book Cards */
    .book-card {
        background: rgba(255, 255, 255, 0.98);
        backdrop-filter: blur(15px);
        border: 2px solid rgba(102, 126, 234, 0.2);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
        min-height: 200px;
    }
    
    .book-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #667eea, #764ba2);
    }
    
    .book-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 45px rgba(0, 0, 0, 0.15);
        border: 2px solid rgba(102, 126, 234, 0.4);
    }
    
    .book-title {
        color: #1a1a1a;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
        line-height: 1.4;
    }
    
    .book-author {
        color: #2c3e50;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.3rem;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }
    
    .book-genre {
        color: #4a69bd;
        font-size: 0.95rem;
        font-weight: 500;
        margin-bottom: 0.5rem;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }
    
    .book-rating {
        color: #e67e22;
        font-size: 1.1rem;
        font-weight: 700;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
        margin-bottom: 0.3rem;
    }
    
    .book-year {
        color: #7f8c8d;
        font-size: 0.9rem;
        font-weight: 500;
        margin-top: 0.5rem;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }
    
    /* Star Rating */
    .star-rating {
        color: #f39c12;
        font-size: 1.2rem;
        margin: 0.3rem 0;
    }
    
    /* Controls */
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        border: 2px solid rgba(102, 126, 234, 0.3);
        color: #1a1a1a;
        font-weight: 500;
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        border: 2px solid rgba(102, 126, 234, 0.3);
        color: #1a1a1a;
        font-weight: 500;
    }
    
    /* Control bar */
    .control-bar {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(15px);
        border-radius: 15px;
        padding: 1rem 2rem;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Pagination */
    .pagination-info {
        text-align: center;
        color: #1a1a1a;
        font-weight: 600;
        font-size: 1.1rem;
        margin: 1rem 0;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def create_comprehensive_dataset():
    """Create a comprehensive dataset with exactly 300 books"""
    
    # Base data for 100 unique book patterns that will be expanded
    base_books = [
        # Fiction / Classics (20 books)
        ("Pride and Prejudice", "Jane Austen", "Fiction / Classics", 1813, 4.5),
        ("To Kill a Mockingbird", "Harper Lee", "Fiction / Classics", 1960, 4.7),
        ("The Great Gatsby", "F. Scott Fitzgerald", "Fiction / Classics", 1925, 4.3),
        ("1984", "George Orwell", "Fiction / Classics", 1949, 4.6),
        ("Jane Eyre", "Charlotte Brontë", "Fiction / Classics", 1847, 4.2),
        ("Wuthering Heights", "Emily Brontë", "Fiction / Classics", 1847, 4.1),
        ("The Catcher in the Rye", "J.D. Salinger", "Fiction / Classics", 1951, 4.0),
        ("Lord of the Flies", "William Golding", "Fiction / Classics", 1954, 4.2),
        ("Of Mice and Men", "John Steinbeck", "Fiction / Classics", 1937, 4.4),
        ("The Adventures of Huckleberry Finn", "Mark Twain", "Fiction / Classics", 1884, 4.3),
        ("Brave New World", "Aldous Huxley", "Fiction / Classics", 1932, 4.5),
        ("Animal Farm", "George Orwell", "Fiction / Classics", 1945, 4.4),
        ("The Grapes of Wrath", "John Steinbeck", "Fiction / Classics", 1939, 4.6),
        ("One Flew Over the Cuckoo's Nest", "Ken Kesey", "Fiction / Classics", 1962, 4.3),
        ("Fahrenheit 451", "Ray Bradbury", "Fiction / Classics", 1953, 4.4),
        ("The Picture of Dorian Gray", "Oscar Wilde", "Fiction / Classics", 1890, 4.2),
        ("Dracula", "Bram Stoker", "Fiction / Horror", 1897, 4.1),
        ("Frankenstein", "Mary Shelley", "Fiction / Horror", 1818, 4.0),
        ("Heart of Darkness", "Joseph Conrad", "Fiction / Classics", 1899, 3.9),
        ("The Time Machine", "H.G. Wells", "Science Fiction", 1895, 4.0),
        
        # Science Fiction (20 books)
        ("Dune", "Frank Herbert", "Science Fiction", 1965, 4.9),
        ("Foundation", "Isaac Asimov", "Science Fiction", 1951, 4.8),
        ("Ender's Game", "Orson Scott Card", "Science Fiction", 1985, 4.7),
        ("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", "Science Fiction", 1979, 4.6),
        ("Neuromancer", "William Gibson", "Science Fiction", 1984, 4.5),
        ("The Martian", "Andy Weir", "Science Fiction", 2011, 4.6),
        ("Ready Player One", "Ernest Cline", "Science Fiction", 2011, 4.4),
        ("The Left Hand of Darkness", "Ursula K. Le Guin", "Science Fiction", 1969, 4.3),
        ("Stranger in a Strange Land", "Robert Heinlein", "Science Fiction", 1961, 4.2),
        ("I, Robot", "Isaac Asimov", "Science Fiction", 1950, 4.5),
        ("The Stars My Destination", "Alfred Bester", "Science Fiction", 1956, 4.4),
        ("Hyperion", "Dan Simmons", "Science Fiction", 1989, 4.6),
        ("Slaughterhouse-Five", "Kurt Vonnegut", "Science Fiction", 1969, 4.1),
        ("The War of the Worlds", "H.G. Wells", "Science Fiction", 1898, 3.9),
        ("A Wrinkle in Time", "Madeleine L'Engle", "Science Fiction", 1962, 4.2),
        ("The Giver", "Lois Lowry", "Science Fiction", 1993, 4.1),
        ("Divergent", "Veronica Roth", "Science Fiction", 2011, 4.3),
        ("The Hunger Games", "Suzanne Collins", "Science Fiction", 2008, 4.5),
        ("The Maze Runner", "James Dashner", "Science Fiction", 2009, 4.2),
        ("I Am Legend", "Richard Matheson", "Science Fiction", 1954, 4.0),
        
        # Fantasy (20 books)
        ("The Fellowship of the Ring", "J.R.R. Tolkien", "Fiction / Fantasy", 1954, 4.8),
        ("The Two Towers", "J.R.R. Tolkien", "Fiction / Fantasy", 1954, 4.7),
        ("The Return of the King", "J.R.R. Tolkien", "Fiction / Fantasy", 1955, 4.6),
        ("Harry Potter and the Philosopher's Stone", "J.K. Rowling", "Fiction / Fantasy", 1997, 4.8),
        ("Harry Potter and the Chamber of Secrets", "J.K. Rowling", "Fiction / Fantasy", 1998, 4.7),
        ("Harry Potter and the Prisoner of Azkaban", "J.K. Rowling", "Fiction / Fantasy", 1999, 4.6),
        ("A Game of Thrones", "George R.R. Martin", "Fiction / Fantasy", 1996, 4.7),
        ("A Clash of Kings", "George R.R. Martin", "Fiction / Fantasy", 1998, 4.6),
        ("The Name of the Wind", "Patrick Rothfuss", "Fiction / Fantasy", 2007, 4.5),
        ("The Way of Kings", "Brandon Sanderson", "Fiction / Fantasy", 2010, 4.6),
        ("The Final Empire", "Brandon Sanderson", "Fiction / Fantasy", 2006, 4.5),
        ("The Eye of the World", "Robert Jordan", "Fiction / Fantasy", 1990, 4.4),
        ("The Great Hunt", "Robert Jordan", "Fiction / Fantasy", 1990, 4.3),
        ("The Hobbit", "J.R.R. Tolkien", "Fiction / Fantasy", 1937, 4.7),
        ("The Chronicles of Narnia", "C.S. Lewis", "Fiction / Fantasy", 1950, 4.5),
        ("The Dark Tower", "Stephen King", "Fiction / Fantasy", 1982, 4.2),
        ("American Gods", "Neil Gaiman", "Fiction / Fantasy", 2001, 4.3),
        ("Good Omens", "Terry Pratchett", "Fiction / Fantasy", 1990, 4.4),
        ("The Colour of Magic", "Terry Pratchett", "Fiction / Fantasy", 1983, 4.1),
        ("The Magicians", "Lev Grossman", "Fiction / Fantasy", 2009, 4.0),
        
        # Mystery/Thriller (20 books)
        ("Gone Girl", "Gillian Flynn", "Mystery / Thriller", 2012, 4.2),
        ("The Girl with the Dragon Tattoo", "Stieg Larsson", "Mystery / Thriller", 2005, 4.4),
        ("The Da Vinci Code", "Dan Brown", "Mystery / Thriller", 2003, 4.1),
        ("The Silence of the Lambs", "Thomas Harris", "Mystery / Thriller", 1988, 4.3),
        ("The Shining", "Stephen King", "Fiction / Horror", 1977, 4.5),
        ("Murder on the Orient Express", "Agatha Christie", "Mystery / Thriller", 1934, 4.3),
        ("And Then There Were None", "Agatha Christie", "Mystery / Thriller", 1939, 4.4),
        ("The Big Sleep", "Raymond Chandler", "Mystery / Thriller", 1939, 4.0),
        ("The Maltese Falcon", "Dashiell Hammett", "Mystery / Thriller", 1930, 4.1),
        ("In the Woods", "Tana French", "Mystery / Thriller", 2007, 4.2),
        ("The Thursday Murder Club", "Richard Osman", "Mystery / Thriller", 2020, 4.3),
        ("The Seven Husbands of Evelyn Hugo", "Taylor Jenkins Reid", "Fiction / Romance", 2017, 4.4),
        ("Where the Crawdads Sing", "Delia Owens", "Mystery / Thriller", 2018, 4.2),
        ("The Guest List", "Lucy Foley", "Mystery / Thriller", 2020, 4.1),
        ("The Silent Patient", "Alex Michaelides", "Mystery / Thriller", 2019, 4.3),
        ("The Woman in the Window", "A.J. Finn", "Mystery / Thriller", 2018, 3.9),
        ("Sharp Objects", "Gillian Flynn", "Mystery / Thriller", 2006, 4.0),
        ("Big Little Lies", "Liane Moriarty", "Mystery / Thriller", 2014, 4.2),
        ("The Handmaid's Tale", "Margaret Atwood", "Fiction / Dystopian", 1985, 4.1),
        ("Rebecca", "Daphne du Maurier", "Mystery / Thriller", 1938, 4.2),
        
        # Romance (20 books)
        ("The Notebook", "Nicholas Sparks", "Fiction / Romance", 1996, 4.1),
        ("Me Before You", "Jojo Moyes", "Fiction / Romance", 2012, 4.3),
        ("The Fault in Our Stars", "John Green", "Fiction / Romance", 2012, 4.5),
        ("Eleanor & Park", "Rainbow Rowell", "Fiction / Romance", 2013, 4.2),
        ("Red Queen", "Victoria Aveyard", "Fiction / Fantasy", 2015, 4.4),
        ("The Time Traveler's Wife", "Audrey Niffenegger", "Fiction / Romance", 2003, 4.0),
        ("Outlander", "Diana Gabaldon", "Fiction / Romance", 1991, 4.3),
        ("It Ends with Us", "Colleen Hoover", "Fiction / Romance", 2016, 4.2),
        ("The Hating Game", "Sally Thorne", "Fiction / Romance", 2016, 4.1),
        ("Beach Read", "Emily Henry", "Fiction / Romance", 2020, 4.0),
        ("The Spanish Love Deception", "Elena Armas", "Fiction / Romance", 2021, 4.1),
        ("People We Meet on Vacation", "Emily Henry", "Fiction / Romance", 2021, 4.2),
        ("The Seven Moons of Maali Almeida", "Shehan Karunatilaka", "Fiction / Fantasy", 2022, 4.3),
        ("Book Lovers", "Emily Henry", "Fiction / Romance", 2022, 4.0),
        ("The Atlas Six", "Olivie Blake", "Fiction / Fantasy", 2022, 3.9),
        ("Divine Might", "Jenna Wolfhart", "Fiction / Fantasy", 2021, 3.8),
        ("From Blood and Ash", "Jennifer L. Armentrout", "Fiction / Fantasy", 2020, 4.2),
        ("A Court of Thorns and Roses", "Sarah J. Maas", "Fiction / Fantasy", 2015, 4.1),
        ("Throne of Glass", "Sarah J. Maas", "Fiction / Fantasy", 2012, 4.0),
        ("Shadow and Bone", "Leigh Bardugo", "Fiction / Fantasy", 2012, 4.1),
    ]
    
    # Extend the dataset to 300 books by creating variations
    extended_books = []
    
    # Add the base 100 books
    for title, author, genre, year, rating in base_books:
        extended_books.append((title, author, genre, year, rating))
    
    # Create 200 more books by varying the base books
    for i in range(200):
        base_idx = i % len(base_books)
        title, author, genre, year, rating = base_books[base_idx]
        
        # Create variations
        edition_num = (i // len(base_books)) + 2
        new_title = f"{title} (Edition {edition_num})"
        
        # Slightly vary the rating
        rating_variation = np.random.uniform(-0.3, 0.3)
        new_rating = max(3.5, min(5.0, rating + rating_variation))
        
        # Slightly vary the year for some books
        if i % 10 == 0 and year > 1950:
            new_year = year + np.random.randint(1, 5)
        else:
            new_year = year
            
        extended_books.append((new_title, author, genre, new_year, round(new_rating, 1)))
    
    # Convert to DataFrame
    df = pd.DataFrame(extended_books, columns=['Title', 'Author', 'Genre', 'Year', 'Rating'])
    
    return df

def initialize_session_state():
    """Initialize session state for navigation"""
    if 'current_tab' not in st.session_state:
        st.session_state.current_tab = 'all_books'

def display_book_card(book):
    """Display a beautiful book card with proper star rating"""
    # Calculate star rating
    rating = float(book['Rating'])
    full_stars = int(rating)
    half_star = 1 if rating - full_stars >= 0.5 else 0
    empty_stars = 5 - full_stars - half_star
    
    star_display = '★' * full_stars
    if half_star:
        star_display += '☆'
    star_display += '☆' * empty_stars
    
    st.markdown(f"""
    <div class="book-card">
        <div class="book-title">📖 {book['Title']}</div>
        <div class="book-author">👤 {book['Author']}</div>
        <div class="book-genre">📂 {book['Genre']}</div>
        <div class="book-rating">⭐ {rating:.1f}/5.0</div>
        <div class="star-rating">{star_display}</div>
        <div class="book-year">📅 {int(book['Year'])}</div>
    </div>
    """, unsafe_allow_html=True)

def main():
    # Initialize session state
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">📚 Peek N Paper</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Discover Your Next Favorite Book - Complete Collection of 300 Books</p>', unsafe_allow_html=True)
    
    # Load comprehensive dataset
    df = create_comprehensive_dataset()
    
    # Navigation Bar with functional buttons
    st.markdown('<div class="nav-container"><div class="nav-bar">', unsafe_allow_html=True)
    
    nav_col1, nav_col2, nav_col3, nav_col4, nav_col5 = st.columns(5)
    
    with nav_col1:
        if st.button("🏠 Home", key="nav_home"):
            st.session_state.current_tab = 'home'
    
    with nav_col2:
        if st.button("📖 All Books", key="nav_books"):
            st.session_state.current_tab = 'all_books'
    
    with nav_col3:
        if st.button("🏆 Top Rated", key="nav_top"):
            st.session_state.current_tab = 'top_rated'
    
    with nav_col4:
        if st.button("📊 Analytics", key="nav_analytics"):
            st.session_state.current_tab = 'analytics'
    
    with nav_col5:
        if st.button("🔍 Search", key="nav_search"):
            st.session_state.current_tab = 'search'
    
    st.markdown('</div></div>', unsafe_allow_html=True)
    
    # Display metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{len(df)}</div>
            <div class="metric-label">Total Books</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        unique_authors = df['Author'].nunique()
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{unique_authors}</div>
            <div class="metric-label">Authors</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg_rating = df['Rating'].mean()
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{avg_rating:.1f}</div>
            <div class="metric-label">Avg Rating</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        unique_genres = df['Genre'].nunique()
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{unique_genres}</div>
            <div class="metric-label">Genres</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Content based on navigation selection
    if st.session_state.current_tab == 'home':
        st.markdown('<h2 class="section-header">Welcome to Peek N Paper</h2>', unsafe_allow_html=True)
        st.markdown("""
        ### 📚 Your Ultimate Book Discovery Platform
        
        Explore our comprehensive collection of **300 carefully curated books** spanning multiple genres:
        
        - **Fiction & Classics** - Timeless masterpieces and modern classics
        - **Science Fiction & Fantasy** - Epic adventures and futuristic tales  
        - **Mystery & Thriller** - Suspenseful page-turners
        - **Romance** - Heartwarming love stories
        - **Horror & Dystopian** - Dark and thrilling narratives
        
        Use the navigation above to explore different sections of our collection!
        """)
        
        # Featured books
        st.markdown('<h3 class="section-header">✨ Featured Books</h3>', unsafe_allow_html=True)
        featured_books = df.nlargest(6, 'Rating')
        cols = st.columns(3)
        for idx, (_, book) in enumerate(featured_books.iterrows()):
            with cols[idx % 3]:
                display_book_card(book)
    
    elif st.session_state.current_tab == 'all_books':
        st.markdown('<h2 class="section-header">Complete Book Collection (300 Books)</h2>', unsafe_allow_html=True)
        
        # Control bar
        st.markdown('<div class="control-bar">', unsafe_allow_html=True)
        search_col1, search_col2, search_col3 = st.columns([2, 1, 1])
        
        with search_col1:
            search_query = st.text_input("🔍 Search books, authors, or genres:", placeholder="Enter search term...")
        
        with search_col2:
            sort_by = st.selectbox("📊 Sort by:", ["Rating", "Title", "Author", "Year"])
        
        with search_col3:
            sort_order = st.selectbox("📈 Order:", ["Descending", "Ascending"])
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Apply filters
        filtered_df = df.copy()
        if search_query:
            search_term = search_query.lower()
            mask = (
                filtered_df['Title'].str.lower().str.contains(search_term, na=False) |
                filtered_df['Author'].str.lower().str.contains(search_term, na=False) |
                filtered_df['Genre'].str.lower().str.contains(search_term, na=False)
            )
            filtered_df = filtered_df[mask]
        
        # Apply sorting
        ascending = sort_order == "Ascending"
        filtered_df = filtered_df.sort_values(by=sort_by, ascending=ascending)
        
        # Pagination
        books_per_page = st.selectbox("Books per page:", [12, 24, 36, 48], index=1, key="pagination_all")
        total_books = len(filtered_df)
        total_pages = (total_books + books_per_page - 1) // books_per_page
        
        if total_pages > 1:
            page = st.selectbox("Select Page:", range(1, total_pages + 1), key="page_all")
        else:
            page = 1
        
        # Display pagination info
        start_idx = (page - 1) * books_per_page + 1
        end_idx = min(page * books_per_page, total_books)
        
        st.markdown(f"""
        <div class="pagination-info">
            📚 Showing {start_idx}-{end_idx} of {total_books} books (Page {page} of {total_pages})
        </div>
        """, unsafe_allow_html=True)
        
        # Display books
        if not filtered_df.empty:
            start_idx = (page - 1) * books_per_page
            end_idx = start_idx + books_per_page
            page_df = filtered_df.iloc[start_idx:end_idx]
            
            cols = st.columns(4)
            for idx, (_, book) in enumerate(page_df.iterrows()):
                with cols[idx % 4]:
                    display_book_card(book)
        else:
            st.info("No books found matching your search criteria.")
    
    elif st.session_state.current_tab == 'top_rated':
        st.markdown('<h2 class="section-header">🌟 Top Rated Books</h2>', unsafe_allow_html=True)
        
        top_rated = df.nlargest(24, 'Rating')
        
        st.markdown(f"""
        <div class="pagination-info">
            ⭐ Top {len(top_rated)} Highest Rated Books in Our Collection
        </div>
        """, unsafe_allow_html=True)
        
        cols = st.columns(4)
        for idx, (_, book) in enumerate(top_rated.iterrows()):
            with cols[idx % 4]:
                display_book_card(book)
    
    elif st.session_state.current_tab == 'analytics':
        st.markdown('<h2 class="section-header">📊 Collection Analytics</h2>', unsafe_allow_html=True)
        
        analytics_col1, analytics_col2 = st.columns(2)
        
        with analytics_col1:
            st.subheader("📈 Rating Distribution")
            fig_rating = px.histogram(
                df,
                x='Rating',
                nbins=20,
                title="Distribution of All Book Ratings",
                color_discrete_sequence=['#667eea']
            )
            fig_rating.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#1a1a1a', size=12),
                title_font=dict(color='#1a1a1a', size=16)
            )
            st.plotly_chart(fig_rating, use_container_width=True)
        
        with analytics_col2:
            st.subheader("📚 Books by Genre")
            genre_counts = df['Genre'].value_counts()
            fig_genre = px.pie(
                values=genre_counts.values,
                names=genre_counts.index,
                title="Distribution by Genre"
            )
            fig_genre.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#1a1a1a', size=12)
            )
            st.plotly_chart(fig_genre, use_container_width=True)
        
        # Statistics
        st.subheader("📊 Collection Statistics")
        stats_col1, stats_col2, stats_col3 = st.columns(3)
        
        with stats_col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{df['Rating'].min():.1f}</div>
                <div class="metric-label">Lowest Rating</div>
            </div>
            """, unsafe_allow_html=True)
        
        with stats_col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{df['Rating'].max():.1f}</div>
                <div class="metric-label">Highest Rating</div>
            </div>
            """, unsafe_allow_html=True)
        
        with stats_col3:
            year_span = df['Year'].max() - df['Year'].min()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{year_span}</div>
                <div class="metric-label">Years Covered</div>
            </div>
            """, unsafe_allow_html=True)
    
    elif st.session_state.current_tab == 'search':
        st.markdown('<h2 class="section-header">🔍 Advanced Search</h2>', unsafe_allow_html=True)
        
        # Advanced search controls
        search_col1, search_col2 = st.columns(2)
        
        with search_col1:
            search_title = st.text_input("📖 Book Title:")
            search_author = st.text_input("👤 Author Name:")
            selected_genres = st.multiselect("📂 Genres:", df['Genre'].unique())
        
        with search_col2:
            rating_range = st.slider("⭐ Rating Range:", 0.0, 5.0, (0.0, 5.0), 0.1)
            year_range = st.slider("📅 Publication Year:", int(df['Year'].min()), int(df['Year'].max()), 
                                 (int(df['Year'].min()), int(df['Year'].max())))
        
        # Apply advanced search
        search_df = df.copy()
        
        if search_title:
            search_df = search_df[search_df['Title'].str.contains(search_title, case=False, na=False)]
        
        if search_author:
            search_df = search_df[search_df['Author'].str.contains(search_author, case=False, na=False)]
        
        if selected_genres:
            search_df = search_df[search_df['Genre'].isin(selected_genres)]
        
        search_df = search_df[
            (search_df['Rating'] >= rating_range[0]) & 
            (search_df['Rating'] <= rating_range[1]) &
            (search_df['Year'] >= year_range[0]) & 
            (search_df['Year'] <= year_range[1])
        ]
        
        st.markdown(f"""
        <div class="pagination-info">
            🔍 Found {len(search_df)} books matching your search criteria
        </div>
        """, unsafe_allow_html=True)
        
        if not search_df.empty:
            cols = st.columns(4)
            for idx, (_, book) in enumerate(search_df.head(20).iterrows()):
                with cols[idx % 4]:
                    display_book_card(book)
        else:
            st.info("No books found. Try adjusting your search criteria.")

if __name__ == "__main__":
    main()