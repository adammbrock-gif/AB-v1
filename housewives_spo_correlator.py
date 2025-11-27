#!/usr/bin/env python3
"""
Real Housewives to SharePoint Online (SPO) Correlation Engine
Maps SPO technical concepts to Real Housewives drama for relatable explanations
"""

import json
import sys
from typing import Dict, List, Optional
from difflib import get_close_matches


class HousewivesSPOCorrelator:
    """Correlate SPO concepts with Real Housewives drama"""

    def __init__(self):
        self.correlations = {
            # Site Architecture & Permissions
            "site collection": {
                "housewives_analogy": "A Housewives Franchise",
                "explanation": "Just like how each Real Housewives city (RHONJ, RHOBH, RHOA) is its own distinct franchise with its own cast and drama, a Site Collection is a top-level container in SPO with its own permissions, settings, and content.",
                "supporting_data": [
                    "Each franchise has its own executive producer (Site Collection Admin)",
                    "Housewives can guest star across franchises (external sharing)",
                    "Each franchise maintains its own storylines and conflicts (separate content databases)",
                    "Franchises can be cancelled independently (deleted without affecting others)"
                ],
                "example": "RHONJ (New Jersey) and RHOBH (Beverly Hills) operate independently, just like your HR Site Collection and Marketing Site Collection can have completely different permissions and content."
            },

            "permissions": {
                "housewives_analogy": "Reunion Seating Chart",
                "explanation": "Andy Cohen's seating arrangement at reunions determines who has the most power and access. Similarly, SPO permissions control who can view, edit, or manage content.",
                "supporting_data": [
                    "Center couch = Full Control (owners)",
                    "Side couch = Edit permissions (members)",
                    "Standing/back row = Read-only (visitors)",
                    "Not invited = No access",
                    "Andy Cohen = Site Collection Administrator (controls everything)"
                ],
                "example": "Teresa Giudice sitting center couch = Full Control. Friend-of appearing for one episode = Limited access visitor."
            },

            "inheritance": {
                "housewives_analogy": "Family Drama Cascading Through Generations",
                "explanation": "When Mama Joyce has beef with Kandi's husband, it affects the whole family. Permission inheritance in SPO works the same way - settings flow down from parent to child unless you break the chain.",
                "supporting_data": [
                    "Top-level drama (parent site) affects everyone below",
                    "Breaking inheritance = 'I'm establishing boundaries!' moment",
                    "Unique permissions = Going no-contact with the family",
                    "Re-inheriting = Family reconciliation at the reunion"
                ],
                "example": "If you break inheritance, it's like NeNe Leakes saying 'I'm done with this group!' - you're establishing your own rules independent of the parent."
            },

            # Content Management
            "document library": {
                "housewives_analogy": "The Receipts Folder",
                "explanation": "Every good Housewife keeps receipts - text screenshots, call logs, Instagram posts. A Document Library is your organized folder of receipts (documents) that you can search, sort, and present at the reunion.",
                "supporting_data": [
                    "Multiple views = Different ways to organize your receipts (by date, by person, by incident)",
                    "Version history = 'I have the ORIGINAL text before she deleted it!'",
                    "Metadata = Tags like 'lying', 'betrayal', 'ally', 'enemy'",
                    "Check-out = 'Nobody touch these receipts while I'm preparing my binder!'"
                ],
                "example": "Denise Richards' 'Bravo, Bravo, Bravo' moment needed receipts. Your Document Library keeps all versions of the documents with timestamps."
            },

            "versioning": {
                "housewives_analogy": "Flashback Footage",
                "explanation": "When producers show flashback footage proving someone changed their story, that's version history. SPO versioning tracks every change to documents so you can see who said what when.",
                "supporting_data": [
                    "Major versions = Different seasons/storylines (Published states)",
                    "Minor versions = Same season, different episodes (Draft edits)",
                    "Version comments = Confessional commentary on the changes",
                    "Restore previous version = 'Let me remind you what you ACTUALLY said...'"
                ],
                "example": "RHOBH showing Dorit's version of events vs. LVP's version with timestamps = Version history proving who's lying."
            },

            "metadata": {
                "housewives_analogy": "Chyron Name Tags",
                "explanation": "Those on-screen tags showing 'Kyle Richards - Wife, Mother, Stirs the Pot' are metadata - structured information that describes and categorizes content.",
                "supporting_data": [
                    "Title = Housewife's name",
                    "Role = Friend-of, Main Cast, Guest",
                    "Status = Married, Divorced, 'It's Complicated'",
                    "Tagline = Custom metadata field",
                    "Net Worth = Managed metadata taxonomy"
                ],
                "example": "Searching for 'all divorced housewives who own a business' is like filtering documents by metadata columns."
            },

            # Collaboration & Workflow
            "co-authoring": {
                "housewives_analogy": "Group Texts Going Off Simultaneously",
                "explanation": "When the group chat is POPPING and everyone's typing at once, sometimes messages cross. Co-authoring in SPO lets multiple people edit the same document at the same time, seeing each other's changes in real-time.",
                "supporting_data": [
                    "Real-time presence = Seeing who's 'typing...'",
                    "AutoSave = Messages send automatically",
                    "Conflict resolution = When two people type the same comeback",
                    "Presence indicators = Read receipts showing who's seen what"
                ],
                "example": "The RHOA ladies all texting about the same drama at Kenya's party = Co-authoring a document with live updates."
            },

            "workflows": {
                "housewives_analogy": "Apology Tour Requirements",
                "explanation": "After a major incident, there's a process: private call, coffee meeting, group discussion, reunion address. Workflows in SPO automate business processes with required steps and approvals.",
                "supporting_data": [
                    "Trigger = The incident that started it all",
                    "Approval stages = Call Bethenny, then Ramona, then group",
                    "Parallel approvals = Apologize to multiple people at once",
                    "Rejection = 'Your apology is not accepted' sends back to start",
                    "Completion = Reunion reconciliation aired on TV"
                ],
                "example": "Candiace's apology tour after a fight follows a workflow: 1) Private call 2) Coffee meeting 3) Group acknowledgment 4) Reunion closure."
            },

            "alerts": {
                "housewives_analogy": "Group Chat Notifications Going CRAZY",
                "explanation": "When someone posts about you on Instagram at 2 AM and your phone explodes with notifications. SPO alerts notify you when content you care about changes.",
                "supporting_data": [
                    "Immediate alerts = '@everyone SHE POSTED ABOUT US'",
                    "Daily summary = Morning recap of last night's drama",
                    "Custom alerts = Only notify me about Teresa-related drama",
                    "Alert fatigue = Too many notifications, mute the group chat"
                ],
                "example": "Setting an alert on a document = asking someone to 'Keep me posted on what she says about this.'"
            },

            # Search & Discovery
            "search": {
                "housewives_analogy": "Bringing Up Old Drama at the Reunion",
                "explanation": "Andy Cohen searching through his stack of cards to find that ONE THING someone said in episode 3 - that's SPO search indexing and retrieving content across your entire environment.",
                "supporting_data": [
                    "Search index = Andy's reunion prep binder",
                    "Crawl schedule = Producers rewatching all episodes",
                    "Search refiners = Filter by season, housewife, topic",
                    "Promoted results = 'The most important drama we need to address'",
                    "Search schema = Categorizing fights by severity"
                ],
                "example": "Andy: 'Now, in Episode 4 you said...' = Search finding that one document from 6 months ago instantly."
            },

            "managed metadata": {
                "housewives_analogy": "Housewives Drama Taxonomy",
                "explanation": "Organizing drama into categories: 'Business Conflicts', 'Family Issues', 'Friend Betrayals', 'Romantic Drama'. Managed metadata creates a controlled vocabulary for tagging content consistently.",
                "supporting_data": [
                    "Term sets = Drama categories",
                    "Terms = Specific types within each category",
                    "Hierarchy = Main drama > Sub-drama > Specific incident",
                    "Synonyms = 'Fight' = 'Altercation' = 'Physical Incident'",
                    "Term store = The complete encyclopedia of all Housewives drama types"
                ],
                "example": "Tagging Teresa's table flip as 'Business Conflicts > Restaurant Drama > Furniture Violence' creates a searchable, organized taxonomy."
            },

            # Integration & Apps
            "power automate": {
                "housewives_analogy": "Automatic Shade Protocol",
                "explanation": "When someone unfollows you on Instagram, your automated response is to unfollow back immediately. Power Automate triggers automatic actions based on events - no manual work needed.",
                "supporting_data": [
                    "Trigger = She unfollowed me",
                    "Condition = If we're in active beef",
                    "Action = Unfollow, unlike all posts, remove from Close Friends",
                    "Notification = Post a cryptic quote on Stories",
                    "Loop = Do this for all her friends too"
                ],
                "example": "When a document is uploaded to 'Legal Issues' folder → automatically notify lawyers, set permissions, and create a task = When Erika Jaffe posts → automatically alert everyone in the group chat."
            },

            "teams integration": {
                "housewives_analogy": "Private Side Conversations During Group Events",
                "explanation": "At the group dinner, you're simultaneously having private conversations in the bathroom, side texts under the table, and whisper campaigns. Teams integrates with SPO to connect chat with files.",
                "supporting_data": [
                    "Teams chat = Side conversations happening in real-time",
                    "Files tab = The receipts everyone's referencing in chat",
                    "Channels = Different topic conversations (Business drama, Family drama)",
                    "Document collaboration = Everyone reviewing the receipts together",
                    "Presence = Seeing who's 'in the bathroom' (available/away/busy)"
                ],
                "example": "Group dinner (SharePoint site) + bathroom gossip sessions (Teams chat) + sharing screenshots (Files) = Full integration."
            },

            # Security & Compliance
            "retention policies": {
                "housewives_analogy": "NDA and Confidentiality Agreements",
                "explanation": "Bravo's rules about what footage must be kept, what can be deleted, and when things can be released. Retention policies in SPO control how long content must be kept and when it can be deleted.",
                "supporting_data": [
                    "Legal hold = Can't delete anything until the lawsuit settles",
                    "Retention period = Must keep reunion footage for 7 years",
                    "Deletion policy = Delete group chat after 90 days",
                    "Preservation = 'This might be needed for the reunion' = litigation hold",
                    "Compliance = Following Bravo's contract requirements"
                ],
                "example": "Erika Jaffe's legal team requiring all documents be preserved = Retention policy set to 'never delete' until legal hold is lifted."
            },

            "dlp": {
                "housewives_analogy": "Production Stopping You From Saying Too Much",
                "explanation": "When you're about to spill tea that would violate NDAs or get Bravo sued, production cuts the conversation or bleeps it out. Data Loss Prevention stops sensitive info from being shared inappropriately.",
                "supporting_data": [
                    "Policy detection = Producer recognizing you're about to say something illegal",
                    "Block action = 'We need to stop filming right now'",
                    "Alert = Legal team gets notified immediately",
                    "Override = Executive producer can allow it with approval",
                    "Audit trail = Recording what was almost said for legal purposes"
                ],
                "example": "Trying to share salary details in an email = DLP blocking it like production stopping you from naming names without legal approval."
            },

            "audit logs": {
                "housewives_analogy": "Production Footage and Camera Receipts",
                "explanation": "Everything is filmed - every conversation, every eye roll, every room you enter. Audit logs track every action taken in SPO so you can see who did what and when.",
                "supporting_data": [
                    "User activity = Which housewife said/did what",
                    "Timestamps = Exact time of the incident",
                    "Location tracking = Which room/scene (site/library)",
                    "Action type = Viewed, edited, deleted, shared",
                    "Confessionals = User's stated reason for the action (comments)"
                ],
                "example": "Producers showing footage of who really started the fight = Audit log showing exactly who deleted that document at 3 AM."
            },

            # Performance & Scale
            "storage limits": {
                "housewives_analogy": "Closet Space in the Villa",
                "explanation": "On housewives trips, there's only so much closet space, and someone always brings 14 suitcases (looking at you, Dorit). Storage limits in SPO mean you need to manage your space wisely.",
                "supporting_data": [
                    "Default quota = Standard closet allocation per person",
                    "Storage warnings = 'We're running out of space!'",
                    "Quota management = Arguing over who gets more closet space",
                    "Cleanup = Deciding what outfits to send home early",
                    "Overage = Paying for extra storage when you exceed limits"
                ],
                "example": "Dorit bringing 47 outfit changes for a 3-day trip = One department using 80% of the site collection storage quota."
            },

            "throttling": {
                "housewives_analogy": "Production Limiting How Much You Can Talk",
                "explanation": "When someone dominates the conversation and won't let anyone else speak, production has to cut them off or take a break. SPO throttling limits how many requests you can make to prevent system overload.",
                "supporting_data": [
                    "Rate limits = You can only interrupt 100 times per hour",
                    "Retry-After = 'Wait your turn, you'll get to speak again'",
                    "429 errors = 'You need to calm down and take a break'",
                    "Gradual backoff = Increasing wait times if you keep interrupting",
                    "Service protection = Ensuring everyone gets a chance to speak"
                ],
                "example": "Ramona monopolizing the conversation until producers make her stop = API throttling when you make too many requests too quickly."
            },

            # Migration & Change
            "migration": {
                "housewives_analogy": "Switching Franchises or Network Moves",
                "explanation": "When a housewife leaves one franchise to potentially join another, or when entire shows move networks. Migration is moving content from one platform (on-premises) to SPO (cloud).",
                "supporting_data": [
                    "Assessment = Reviewing contract and fit for new franchise",
                    "Planning = Negotiating terms and timeline",
                    "Pilot migration = Guest appearance to test fit",
                    "Full migration = Officially switching franchises",
                    "Post-migration = Adjusting to new cast dynamics and rules"
                ],
                "example": "Moving from legacy file shares to SharePoint Online = Housewife moving from cable to streaming platform with new features and rules."
            },

            "change management": {
                "housewives_analogy": "Cast Shake-Ups Between Seasons",
                "explanation": "When producers demote a main housewife to 'friend of' or bring in new cast members, there's drama and adjustment. Change management helps users adapt to new SPO features or processes.",
                "supporting_data": [
                    "Communication = Announcement of cast changes",
                    "Training = New housewives learning group dynamics",
                    "Adoption = Existing cast accepting the changes",
                    "Resistance = 'I've been here since Season 1!' (reluctant users)",
                    "Champions = OGs who help new cast members adjust"
                ],
                "example": "Introducing a new SharePoint intranet = Bringing in 3 new housewives mid-season and expecting everyone to adjust gracefully."
            },

            # Additional concepts
            "lists": {
                "housewives_analogy": "Slam Book / Burn Book",
                "explanation": "A structured list tracking important information - who said what, who owes apologies, who's feuding with whom. SPO Lists organize data in rows and columns with custom fields.",
                "supporting_data": [
                    "Columns = Categories (Name, Offense, Apology Status, Severity)",
                    "Items = Individual entries for each incident",
                    "Views = Show only active feuds vs. resolved drama",
                    "Validation = Can't mark as 'Resolved' without apology date",
                    "Conditional formatting = Highlight severe offenses in red"
                ],
                "example": "Keeping a list of who needs to apologize to whom with status tracking = SharePoint list with custom columns and views."
            },

            "site templates": {
                "housewives_analogy": "Franchise Formula Template",
                "explanation": "Every Real Housewives franchise follows a template: dinner parties, trips, taglines, reunions, drama structure. Site templates in SPO provide pre-built structures for common needs.",
                "supporting_data": [
                    "Team site = Standard franchise setup",
                    "Communication site = Special events/spin-offs format",
                    "Custom template = Your own franchise formula",
                    "Hub site = All-Stars bringing franchises together",
                    "Modern vs Classic = Current season format vs. original 2006 OC style"
                ],
                "example": "Starting a new department site from a template = Launching a new franchise using the proven Housewives formula."
            },

            "external sharing": {
                "housewives_analogy": "Bringing Non-Cast Friends to Events",
                "explanation": "When housewives bring their friends who aren't on the show to group events, creating awkward dynamics. External sharing lets you invite people outside your organization to access content.",
                "supporting_data": [
                    "Guest access = Friend-of appearing at the party",
                    "Anyone links = Open invite to the event (risky!)",
                    "Specific people = Sending personal invite",
                    "Expiration = 'You can only come to THIS dinner'",
                    "Permissions = Can observe but can't vote on group decisions"
                ],
                "example": "Sharing a document with external partners = Inviting significant others to the cast trip - they're there but not really part of the group."
            },

            "hub sites": {
                "housewives_analogy": "All-Stars / Ultimate Girls Trip",
                "explanation": "When housewives from different franchises come together for a special season while maintaining their home franchise identity. Hub sites connect related sites while preserving independence.",
                "supporting_data": [
                    "Hub association = Being part of All-Stars while staying on RHONY",
                    "Shared navigation = Universal Bravo-wide resources",
                    "Common branding = All-Stars logo across all franchises",
                    "Independent sites = Each housewife still has their own storyline",
                    "Rollup web parts = Aggregating drama from all franchises"
                ],
                "example": "HR hub site connecting Benefits, Payroll, Recruiting sites = Ultimate Girls Trip connecting housewives from NY, Atlanta, and Beverly Hills."
            },

            "recycle bin": {
                "housewives_analogy": "Deleted Instagram Posts Still Available to Screenshots",
                "explanation": "You can delete that regrettable post, but it's not really gone - someone screenshotted it, and you can restore it if needed. Recycle bin holds deleted items for recovery.",
                "supporting_data": [
                    "First-stage = Recently deleted posts (can recover yourself)",
                    "Second-stage = Posts deleted from trash (need admin to recover)",
                    "Retention period = 93 days before permanent deletion",
                    "Restore = 'Actually, I need that receipt back'",
                    "Permanent deletion = After 93 days it's truly gone (unless someone screenshot it)"
                ],
                "example": "Accidentally deleting important documents = Deleting a post in anger but needing it back for the reunion receipts."
            }
        }

        # Create a searchable index of all terms
        self.term_index = list(self.correlations.keys())

    def search_term(self, search_query: str) -> Optional[str]:
        """Find the best matching SPO term for the search query"""
        search_lower = search_query.lower().strip()

        # Exact match
        if search_lower in self.correlations:
            return search_lower

        # Fuzzy match
        matches = get_close_matches(search_lower, self.term_index, n=1, cutoff=0.6)
        if matches:
            return matches[0]

        # Partial match
        for term in self.term_index:
            if search_lower in term or term in search_lower:
                return term

        return None

    def get_correlation(self, spo_term: str) -> Optional[Dict]:
        """Get the correlation data for a specific SPO term"""
        term = self.search_term(spo_term)
        if term:
            return {
                "spo_term": term,
                **self.correlations[term]
            }
        return None

    def get_all_terms(self) -> List[str]:
        """Get list of all available SPO terms"""
        return sorted(self.term_index)

    def format_correlation(self, correlation: Dict) -> str:
        """Format correlation data for pretty display"""
        if not correlation:
            return "No correlation found."

        output = []
        output.append("=" * 80)
        output.append(f"SPO TERM: {correlation['spo_term'].upper()}")
        output.append("=" * 80)
        output.append("")
        output.append(f"🎬 HOUSEWIVES ANALOGY: {correlation['housewives_analogy']}")
        output.append("")
        output.append("📝 EXPLANATION:")
        output.append(f"   {correlation['explanation']}")
        output.append("")
        output.append("💎 SUPPORTING DATA POINTS:")
        for i, point in enumerate(correlation['supporting_data'], 1):
            output.append(f"   {i}. {point}")
        output.append("")
        output.append("🔍 EXAMPLE:")
        output.append(f"   {correlation['example']}")
        output.append("")
        output.append("=" * 80)

        return "\n".join(output)


def main():
    """CLI interface for the correlation engine"""
    correlator = HousewivesSPOCorrelator()

    if len(sys.argv) < 2:
        print("Real Housewives to SharePoint Online Correlation Engine")
        print("=" * 80)
        print("\nUsage:")
        print("  python housewives_spo_correlator.py <spo_term>")
        print("  python housewives_spo_correlator.py --list")
        print("  python housewives_spo_correlator.py --random")
        print("\nExamples:")
        print("  python housewives_spo_correlator.py permissions")
        print("  python housewives_spo_correlator.py 'document library'")
        print("  python housewives_spo_correlator.py versioning")
        print("\n" + "=" * 80)
        return

    command = " ".join(sys.argv[1:]).strip()

    if command == "--list":
        print("\nAvailable SPO Terms:")
        print("=" * 80)
        for term in correlator.get_all_terms():
            print(f"  • {term}")
        print("=" * 80)
        print(f"\nTotal: {len(correlator.get_all_terms())} terms available")
        return

    if command == "--random":
        import random
        term = random.choice(correlator.get_all_terms())
        print(f"\n🎲 Random term selected: {term}\n")
        correlation = correlator.get_correlation(term)
    else:
        correlation = correlator.get_correlation(command)

    if correlation:
        print("\n" + correlator.format_correlation(correlation))
    else:
        print(f"\n❌ No correlation found for '{command}'")
        print("\nDid you mean one of these?")
        matches = get_close_matches(command.lower(), correlator.term_index, n=5, cutoff=0.3)
        for match in matches:
            print(f"  • {match}")
        print("\nUse --list to see all available terms")


if __name__ == "__main__":
    main()
