"""Modern theme management for JKRTC Accounting Software"""

class ModernTheme:
    """Centralized theme configuration"""
    
    # Primary Colors
    PRIMARY_COLOR = '#1A237E'      # Deep blue
    PRIMARY_LIGHT = '#3F51B5'       # Light blue
    ACCENT_COLOR = '#FF6F00'        # Orange
    ACCENT_LIGHT = '#FFB74D'        # Light orange
    
    # Status Colors
    SUCCESS_COLOR = '#2E7D32'       # Green
    WARNING_COLOR = '#F57F17'       # Amber
    ERROR_COLOR = '#C62828'         # Red
    INFO_COLOR = '#00838F'          # Teal
    
    # Background Colors
    BG_PRIMARY = '#F5F5F5'          # Light gray
    BG_SECONDARY = '#EEEEEE'        # Lighter gray
    BG_TERTIARY = '#FFFFFF'         # White
    
    # Text Colors
    TEXT_PRIMARY = '#212121'        # Dark gray
    TEXT_SECONDARY = '#757575'      # Medium gray
    TEXT_DISABLED = '#BDBDBD'       # Light gray
    TEXT_INVERSE = '#FFFFFF'        # White
    
    # Specific Module Colors
    HSD_COLOR = '#1a237e'           # Deep blue
    OTHER_HEADS_COLOR = '#B71C1C'   # Dark red
    SPARES_COLOR = '#2E7D32'        # Dark green
    CHT_COLOR = '#00838F'           # Teal
    SUBSIDIARY_COLOR = '#4527A0'    # Purple
    
    # Font Families
    FONT_PRIMARY = 'Segoe UI'
    FONT_MONO = 'Courier New'
    
    # Font Sizes
    FONT_TITLE = 20
    FONT_SUBTITLE = 14
    FONT_NORMAL = 10
    FONT_SMALL = 8
    
    @staticmethod
    def get_ledger_color(ledger_type):
        """Get color for specific ledger type"""
        colors = {
            'hsd': ModernTheme.HSD_COLOR,
            'other_heads': ModernTheme.OTHER_HEADS_COLOR,
            'spares': ModernTheme.SPARES_COLOR,
            'cht': ModernTheme.CHT_COLOR,
            'subsidiary': ModernTheme.SUBSIDIARY_COLOR,
        }
        return colors.get(ledger_type, ModernTheme.PRIMARY_COLOR)
