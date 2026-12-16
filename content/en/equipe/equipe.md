+++
widget = "people"  # Use the People widget
headless = true  # This file represents a page section.
weight = 10

# ... Put Your Section Options Here (title etc.) ...

[content]
  # Choose which groups/teams of users to display.
  #   Edit `user_groups` in each user's profile to add them to one or more of these groups.
  user_groups = ["Coordinator",
                 "Team",
                 "Collaborators"]

[content.group_titles]
  Coordinator = "Coordination"
  Team = "Lab team"
  Collaborators = "Collaborator network"

[design]
  # Show user's social networking links? (true/false)
  show_social = false

  # Show user's interests? (true/false)
  show_interests = false

+++