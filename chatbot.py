# ===== chatbot.py (OPTIMIZED) =====

import random
from difflib import SequenceMatcher

class SkillConnectChatbot:
    """Optimized Chatbot for SkillConnect with essential features"""
    
    def __init__(self):
        self.responses = {
            # ============ GREETINGS ============
            'hello': [
                'Hello! 👋 Welcome to SkillConnect! How can I help you today?',
                'Hi there! 😊 What would you like to know?',
                'Hey! Welcome to SkillConnect! 🎓'
            ],
            'hi': [
                'Hello! 👋 How can I help?',
                'Hi! What can I do for you?'
            ],
            
            # ============ PLATFORM OVERVIEW ============
            'what is skillconnect': [
                'SkillConnect is a platform connecting instructors and students for skill-sharing and learning. Instructors create workshops, students enroll and earn certificates! 🎓'
            ],
            'features': [
                'SkillConnect features:\n✓ User authentication (students & instructors)\n✓ Workshop/course management\n✓ Video-based learning\n✓ Certificate generation\n✓ Review & rating system\n✓ Progress tracking\n✓ Profile management\n\nAny specific feature? 🚀'
            ],
            
            # ============ STUDENT ENROLLMENT ============
            'enroll': [
                'To enroll in a workshop:\n1. Go to Workshops\n2. Find a course\n3. Click "Enroll Now"\n4. Start learning! 📚'
            ],
            'how to enroll': [
                'Simply:\n1. Go to Workshops section\n2. Browse courses\n3. Click "Enroll Now"\n4. Instant access! 🎯'
            ],
            
            # ============ CERTIFICATES ============
            'certificate': [
                'After completing a course:\n1. Instructor marks you complete\n2. Certificate is issued automatically\n3. Download from Certificates section\n4. It\'s yours forever! 🎖️'
            ],
            'how to get certificate': [
                '1. Complete the workshop ✓\n2. Instructor marks complete ✓\n3. Certificate generated ✓\n4. Download as PDF ✓\n\nEach certificate has a unique code! 🎓'
            ],
            'download certificate': [
                'To download:\n1. Go to "Certificates" in dashboard\n2. View your certificates\n3. Click "Download"\n4. Save as PDF 📄'
            ],
            
            # ============ VIDEOS & LEARNING ============
            'watch video': [
                'To watch videos:\n1. Go to "My Courses"\n2. Find your workshop\n3. Click "Watch Video"\n4. Watch unlimited times! 🎬'
            ],
            'video': [
                'Videos available 24/7!\n• Go to My Courses\n• Click "Watch Video"\n• Pause and resume anytime\n• Rewatch as many times as you want! 📹'
            ],
            
            # ============ REVIEWS & RATINGS ============
            'review': [
                'After watching, you can:\n1. Rate 1-5 stars ⭐\n2. Leave a comment\n3. Help other students decide\n\nYour feedback matters! 💬'
            ],
            'rating': [
                'Rate workshops on this scale:\n⭐ 1 star - Needs improvement\n⭐⭐ 2 stars - Below average\n⭐⭐⭐ 3 stars - Average\n⭐⭐⭐⭐ 4 stars - Good\n⭐⭐⭐⭐⭐ 5 stars - Excellent! 🌟'
            ],
            
            # ============ INSTRUCTOR FEATURES ============
            'create workshop': [
                'To create a workshop:\n1. Go to Instructor Dashboard\n2. Click "Create Workshop"\n3. Enter title, description, category\n4. Upload video or add link\n5. Add topics and publish! 🎬'
            ],
            'upload video': [
                'Video requirements:\n✓ Formats: MP4, AVI, MOV, MKV, WebM\n✓ Max size: 500MB\n✓ Or use YouTube/Vimeo links\n\nUpload in workshop creation! 📹'
            ],
            'manage students': [
                'As instructor, you can:\n1. View all enrolled students\n2. Track their progress\n3. Mark students complete\n4. Generate certificates\n5. View reviews\n\nOrganize everything! 📊'
            ],
            'mark complete': [
                'To mark student complete:\n1. Go to Students section\n2. Find the enrollment\n3. Click "Mark Complete"\n4. Certificate auto-generated 🏆\n\nRecognize achievement! 🎉'
            ],
            
            # ============ WORKSHOPS & COURSES ============
            'browse courses': [
                'To find courses:\n1. Go to Workshops\n2. Filter by category\n3. Filter by skill level\n4. Read descriptions\n5. Enroll! 🔍'
            ],
            'workshop categories': [
                'Available categories:\n• Design & UI/UX\n• Coding & Web Dev\n• Music & Production\n• Photography\n• Freelancing\n• Animation\n• Marketing\n• Art & Painting 🎨'
            ],
            'search': [
                'Use search to:\n1. Open Workshops\n2. Type course name\n3. Press Enter\n4. View results\n5. Enroll! 🔎'
            ],
            
            # ============ AUTHENTICATION ============
            'login': [
                'To login:\n1. Choose Student or Instructor\n2. Go to login page\n3. Enter email & password\n4. Click Login\n5. Access dashboard! 🔐'
            ],
            'register': [
                'To register:\n1. Click Register\n2. Choose user type\n3. Enter name, email, password\n4. Complete registration\n5. Login! 🎉'
            ],
            'student login': [
                'Student login:\n1. Go to Student Login page\n2. Enter credentials\n3. Access student dashboard\n4. Browse and enroll! 📚'
            ],
            'instructor login': [
                'Instructor login:\n1. Go to Instructor Login\n2. Enter credentials\n3. Access instructor dashboard\n4. Create workshops! 🎬'
            ],
            
            # ============ PROFILES ============
            'profile': [
                'Your profile includes:\n• Name and contact info\n• Date of birth\n• Phone number\n• About section\n• Profile picture\n\nEdit anytime! 👤'
            ],
            
            # ============ HELP & SUPPORT ============
            'help': [
                'I can help with:\n📚 Enrollment & courses\n🎓 Certificates\n🎬 Video learning\n⭐ Reviews & ratings\n👥 Workshop creation\n🔐 Login & profiles\n\nWhat do you need? 🤔'
            ],
            'support': [
                'Need help?\n📧 Email: skillconnect@gmail.com\n📞 Phone: +919876453421\n📍 Location: Hyderabad, India\n\nWe\'re here for you! 😊'
            ],
            'contact': [
                '📧 Email: skillconnect@gmail.com\n📞 Phone: +919876453421\n📍 Location: Hyderabad, India\n\nReach out anytime! 📬'
            ],
            
            # ============ GRATITUDE ============
            'thanks': [
                'You\'re welcome! 😊 Anything else?',
                'Happy to help! 🚀'
            ],
            'thank you': [
                'My pleasure! 🙏 Let me know if you need more!'
            ],
            
            # ============ DEFAULT (Unknown Questions) ============
            'default': [
                'I\'m not sure about that! 🤔\n\nFor more help:\n📞 Phone: +919876453421\n📧 Email: skillconnect@gmail.com\n\nOur team can answer any question! 😊',
                'I don\'t have info on that topic. 🤷\n\nPlease contact us:\n📞 +919876453421\n📧 skillconnect@gmail.com\n\nWe\'re happy to help! 🙌',
                'That\'s a great question! I\'m still learning.\n\nContact our team:\n📞 +919876453421\n📧 skillconnect@gmail.com\n\nThey\'ll help! ✨'
            ]
        }
    
    def similarity(self, a, b):
        """Calculate similarity between two strings"""
        return SequenceMatcher(None, a, b).ratio()
    
    def find_best_match(self, user_message):
        """Find the best matching key for user message"""
        message_lower = user_message.lower().strip()
        
        # Direct keyword matches
        for key in self.responses.keys():
            if key in message_lower and key != 'default':
                return key
        
        # Fuzzy matching
        best_match = 'default'
        best_score = 0.4
        
        for key in self.responses.keys():
            if key != 'default':
                score = self.similarity(message_lower, key)
                if score > best_score:
                    best_score = score
                    best_match = key
        
        return best_match
    
    def get_response(self, user_message):
        """Get chatbot response"""
        matched_key = self.find_best_match(user_message)
        return random.choice(self.responses[matched_key])

# Create chatbot instance
chatbot = SkillConnectChatbot()