"""
Music Bingo Card Generator
Generates hen do themed music bingo cards from a playlist.

Easy configuration at the top of the file!
"""

import random
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# =============================================================================
# EASY CONFIGURATION - Change these values as needed!
# =============================================================================

# Number of bingo cards to generate
NUM_CARDS = 16

# Grid size (rows x columns)
ROWS = 5
COLS = 5

# Title on each card
CARD_TITLE = "Hen Do Music Bingo"

# Output filename
OUTPUT_FILENAME = "hen_do_music_bingo.pdf"

# =============================================================================
# PLAYLIST DATA - Songs from Amazon Music Playlist "Hen do Bingo"
# Format: ("Song Title", "Artist")
# Total: 69 songs
# =============================================================================

PLAYLIST = [
    ("Marry You", "Bruno Mars"),
    ("Raise Your Glass", "P!nk"),
    ("Love Story", "Taylor Swift"),
    ("Marry The Night", "Lady Gaga"),
    ("My Girl", "The Temptations"),
    ("Like a Virgin", "Madonna"),
    ("Get the Party Started", "P!nk"),
    ("Girls Just Want to Have Fun", "Cyndi Lauper"),
    ("It's Raining Men", "The Weather Girls"),
    ("White Wedding", "Billy Idol"),
    ("I Gotta Feeling", "Black Eyed Peas"),
    ("I'd Do Anything For Love", "Meat Loaf"),
    ("One Day Like This", "Elbow"),
    ("Dear Future Husband", "Meghan Trainor"),
    ("Feeling Good", "Michael Bublé"),
    ("I Wanna Dance with Somebody", "Whitney Houston"),
    ("Just the Way You Are", "Bruno Mars"),
    ("Dancing Queen", "ABBA"),
    ("Walking On Sunshine", "Katrina & The Waves"),
    ("Can't Get You out of My Head", "Kylie Minogue"),
    ("Somebody To Love", "Queen"),
    ("Thinking out Loud", "Ed Sheeran"),
    ("Celebration", "Kool and The Gang"),
    ("It Only Takes a Minute", "Take That"),
    ("I'm Gonna Be (500 Miles)", "The Proclaimers"),
    ("Time of My Life", "Bill Medley"),
    ("Rude", "MAGIC!"),
    ("Everything", "Michael Bublé"),
    ("Everywhere", "Fleetwood Mac"),
    ("Gimme! Gimme! Gimme!", "ABBA"),
    ("feelslikeimfallinginlove", "Coldplay"),
    ("Young Hearts Run Free", "Candi Staton"),
    ("Hold On", "Wilson Phillips"),
    ("Girl on Fire", "Alicia Keys"),
    ("We Like To Party!", "Vengaboys"),
    ("You Can't Hurry Love", "Phil Collins"),
    ("A Little Respect", "Erasure"),
    ("I Think We're Alone Now", "Tiffany"),
    ("I Do, I Do, I Do, I Do, I Do", "ABBA"),
    ("She's So Lovely", "Scouting For Girls"),
    ("Take on Me", "A-Ha"),
    ("Don't Stop Me Now", "Queen"),
    ("Uptown Funk", "Mark Ronson"),
    ("Mamma Mia", "ABBA"),
    ("Lover", "Taylor Swift"),
    ("All Of Me", "John Legend"),
    ("Jump (For My Love)", "The Pointer Sisters"),
    ("Golden", "HUNTR/X"),
    ("Shallow", "Lady Gaga"),
    ("Proud Mary", "Tina Turner"),
    ("Saving All My Love for You", "Whitney Houston"),
    ("Wonder", "Naughty Boy ft. Emeli Sandé"),
    ("WHERE IS MY HUSBAND!", "RAYE"),
    ("Wannabe", "Spice Girls"),
    ("From Now On", "Hugh Jackman"),
    ("Rasputin", "Majestic"),
    ("HOT TO GO!", "Chappell Roan"),
    ("Greatest Day", "Take That"),
    ("Dance The Night", "Dua Lipa"),
    ("Relight My Fire", "Take That"),
    ("Red Light Spells Danger", "Billy Ocean"),
    ("Don't Stop 'Til You Get Enough", "Michael Jackson"),
    ("You Make Me Feel (Mighty Real)", "Sylvester"),
    ("Funkytown", "Lipps Inc."),
    ("Livin' On A Prayer", "Bon Jovi"),
    ("Good Times", "Chic"),
    ("Crazy In Love", "Beyoncé"),
]

# =============================================================================
# HEN DO THEME COLORS
# =============================================================================

# Pretty pinks and rose golds for hen do theme
HEN_PINK = colors.HexColor("#FF69B4")  # Hot pink
HEN_LIGHT_PINK = colors.HexColor("#FFB6C1")  # Light pink
HEN_ROSE = colors.HexColor("#FF1493")  # Deep pink
HEN_BLUSH = colors.HexColor("#FFF0F5")  # Lavender blush (background)
HEN_GOLD = colors.HexColor("#FFD700")  # Gold accent
HEN_ROSE_GOLD = colors.HexColor("#B76E79")  # Rose gold
CARD_BORDER = colors.HexColor("#C71585")  # Medium violet red
TEXT_COLOR = colors.HexColor("#4A0028")  # Dark burgundy for text


def create_bingo_cards():
    """Generate music bingo cards as a PDF."""
    
    # Validate we have enough songs
    cells_per_card = ROWS * COLS
    if len(PLAYLIST) < cells_per_card:
        print(f"Warning: Playlist has {len(PLAYLIST)} songs but each card needs {cells_per_card} cells.")
        print("Some songs will be repeated on cards.")
    
    # A4 page dimensions
    page_width, page_height = A4
    
    # Calculate card dimensions (2 cards per page, with margins)
    margin = 15 * mm
    spacing = 10 * mm  # Space between cards
    
    card_width = page_width - (2 * margin)
    card_height = (page_height - (2 * margin) - spacing) / 2
    
    # Create PDF
    c = canvas.Canvas(OUTPUT_FILENAME, pagesize=A4)
    
    cards_on_page = 0
    
    for card_num in range(NUM_CARDS):
        # Determine position (top or bottom of page)
        if cards_on_page == 0:
            # Top card
            card_x = margin
            card_y = page_height - margin - card_height
        else:
            # Bottom card
            card_x = margin
            card_y = margin
        
        # Draw the card
        draw_bingo_card(c, card_x, card_y, card_width, card_height, card_num + 1)
        
        cards_on_page += 1
        
        # Start new page after 2 cards
        if cards_on_page >= 2:
            c.showPage()
            cards_on_page = 0
    
    # Handle odd number of cards (finish last page)
    if cards_on_page > 0:
        c.showPage()
    
    c.save()
    print(f"✨ Generated {NUM_CARDS} bingo cards in '{OUTPUT_FILENAME}'")
    print(f"   Grid size: {ROWS} rows x {COLS} columns")
    print(f"   Cards per page: 2")
    print(f"   Total pages: {(NUM_CARDS + 1) // 2}")


def draw_bingo_card(c, x, y, width, height, card_number):
    """Draw a single bingo card at the specified position."""
    
    # Background with rounded corners effect
    c.setFillColor(HEN_BLUSH)
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(3)
    c.roundRect(x, y, width, height, 10, fill=1, stroke=1)
    
    # Title section
    title_height = 18 * mm
    title_y = y + height - title_height
    
    # Title background
    c.setFillColor(HEN_PINK)
    c.roundRect(x + 5, title_y, width - 10, title_height - 5, 8, fill=1, stroke=0)
    
    # Draw decorative hearts
    draw_hearts(c, x + 15, title_y + title_height/2 - 2, 8)
    draw_hearts(c, x + width - 25, title_y + title_height/2 - 2, 8)
    
    # Title text
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 18)
    title_text_width = c.stringWidth(CARD_TITLE, "Helvetica-Bold", 18)
    c.drawString(x + (width - title_text_width) / 2, title_y + 4, CARD_TITLE)
    
    # Card number (small, in corner)
    c.setFillColor(HEN_ROSE_GOLD)
    c.setFont("Helvetica", 8)
    c.drawString(x + width - 25, y + 3, f"Card #{card_number}")
    
    # Grid section
    grid_top = title_y - 3
    grid_height = grid_top - y - 8
    grid_width = width - 16
    grid_x = x + 8
    grid_y = y + 5
    
    cell_width = grid_width / COLS
    cell_height = grid_height / ROWS
    
    # Select random songs for this card
    if len(PLAYLIST) >= ROWS * COLS:
        selected_songs = random.sample(PLAYLIST, ROWS * COLS)
    else:
        # If not enough songs, allow repeats
        selected_songs = random.choices(PLAYLIST, k=ROWS * COLS)
    
    song_index = 0
    
    for row in range(ROWS):
        for col in range(COLS):
            cell_x = grid_x + (col * cell_width)
            cell_y = grid_top - ((row + 1) * cell_height)
            
            # Alternating cell colors for visual interest
            if (row + col) % 2 == 0:
                c.setFillColor(colors.white)
            else:
                c.setFillColor(HEN_LIGHT_PINK)
            
            c.setStrokeColor(HEN_ROSE)
            c.setLineWidth(1.5)
            c.rect(cell_x, cell_y, cell_width, cell_height, fill=1, stroke=1)
            
            # Draw song info in cell
            song_title, artist = selected_songs[song_index]
            draw_cell_text(c, cell_x, cell_y, cell_width, cell_height, song_title, artist)
            
            song_index += 1


def draw_cell_text(c, x, y, width, height, song_title, artist):
    """Draw song title and artist in a cell, with text wrapping up to 2 lines."""
    
    padding = 2 * mm
    text_width = width - (2 * padding)
    
    # Calculate font sizes based on cell size
    title_font_size = min(9, height / 5)
    artist_font_size = min(7, title_font_size - 1.5)
    line_spacing = title_font_size + 1
    
    # Wrap song title to max 2 lines
    c.setFont("Helvetica-Bold", title_font_size)
    title_lines = wrap_text(c, song_title, "Helvetica-Bold", title_font_size, text_width, max_lines=2)
    
    # Calculate vertical positions based on number of title lines
    num_title_lines = len(title_lines)
    
    # Position everything centered vertically in the cell
    # Total text block: title lines + artist line
    total_text_height = (num_title_lines * line_spacing) + artist_font_size + 2
    start_y = y + (height + total_text_height) / 2 - title_font_size
    
    # Draw song title lines (bold, dark color)
    c.setFillColor(TEXT_COLOR)
    c.setFont("Helvetica-Bold", title_font_size)
    
    for i, line in enumerate(title_lines):
        line_width = c.stringWidth(line, "Helvetica-Bold", title_font_size)
        line_x = x + (width - line_width) / 2
        line_y = start_y - (i * line_spacing)
        c.drawString(line_x, line_y, line)
    
    # Artist (smaller, lighter color) - positioned below title
    c.setFillColor(HEN_ROSE_GOLD)
    c.setFont("Helvetica-Oblique", artist_font_size)
    
    display_artist = truncate_text(c, artist, "Helvetica-Oblique", artist_font_size, text_width)
    
    artist_text_width = c.stringWidth(display_artist, "Helvetica-Oblique", artist_font_size)
    artist_x = x + (width - artist_text_width) / 2
    artist_y = start_y - (num_title_lines * line_spacing) - 1
    
    c.drawString(artist_x, artist_y, display_artist)


def wrap_text(c, text, font_name, font_size, max_width, max_lines=2):
    """Wrap text to multiple lines, respecting max_lines limit."""
    
    # If it fits on one line, return as-is
    if c.stringWidth(text, font_name, font_size) <= max_width:
        return [text]
    
    words = text.split()
    lines = []
    current_line = ""
    
    for word in words:
        test_line = f"{current_line} {word}".strip() if current_line else word
        
        if c.stringWidth(test_line, font_name, font_size) <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
                if len(lines) >= max_lines:
                    break
                current_line = word
            else:
                # Single word too long - truncate it
                current_line = word
    
    # Add remaining text
    if current_line and len(lines) < max_lines:
        lines.append(current_line)
    
    # If we hit max_lines and there's more text, truncate the last line
    if len(lines) == max_lines:
        remaining_words = words[sum(len(line.split()) for line in lines):]
        if remaining_words:
            # There's overflow - truncate last line with ellipsis
            last_line = lines[-1]
            while c.stringWidth(last_line + "...", font_name, font_size) > max_width and len(last_line) > 0:
                last_line = last_line[:-1].rstrip()
            lines[-1] = last_line + "..."
    
    return lines if lines else [truncate_text(c, text, font_name, font_size, max_width)]


def truncate_text(c, text, font_name, font_size, max_width):
    """Truncate text with ellipsis if it exceeds max_width."""
    if c.stringWidth(text, font_name, font_size) <= max_width:
        return text
    
    while len(text) > 0 and c.stringWidth(text + "...", font_name, font_size) > max_width:
        text = text[:-1]
    
    return text + "..." if text else "..."


def draw_hearts(c, x, y, size):
    """Draw a decorative heart shape."""
    c.setFillColor(colors.white)
    
    # Simple heart using circles and triangle
    r = size / 4
    c.circle(x - r, y + r, r, fill=1, stroke=0)
    c.circle(x + r, y + r, r, fill=1, stroke=0)
    
    # Triangle bottom
    path = c.beginPath()
    path.moveTo(x - size/2, y + r/2)
    path.lineTo(x + size/2, y + r/2)
    path.lineTo(x, y - size/2)
    path.close()
    c.drawPath(path, fill=1, stroke=0)


def main():
    """Main entry point."""
    print("🎀 Hen Do Music Bingo Card Generator 🎀")
    print("=" * 45)
    
    # Check for required library
    try:
        from reportlab.lib.pagesizes import A4
    except ImportError:
        print("\n❌ Error: reportlab library not installed!")
        print("   Install it with: pip install reportlab")
        return
    
    create_bingo_cards()
    print("\n🥂 Happy Hen Do! 🥂")


if __name__ == "__main__":
    main()
