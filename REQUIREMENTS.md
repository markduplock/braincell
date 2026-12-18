# Requirements

## User Story: Creating and Saving a New Page
As a software engineer, I want to be able to create and save new pages in a locally hosted wiki, so that I can retrieve and update that knowledge easily in the future.

## Acceptance Criteria

### Creating and Saving a New Page
Given that I've just learnt a new Linux command that has not been recorded in Braincell.
When I create a new page, add a title, content that includes the command to the page and save it.
Then the new page should display the updated title and contents on reload.

### Saving a Page with an Empty Title Field
Given that the user is creating a new page and has entered content into the general content field.
When the user clicks save without entering a page title.
Then the page should remain unsaved and form validation should alert the user to the missing title without losing the existing unsaved page content.

### Saving a Page When the Title Contains Whitespace at the Start or End
Given that the user is creating a new page and has entered content into the general content field and has entered a title into the title field that has whitespace at the start, at the end, or both.
When the user presses save.
Then the whitespace at the start, at the end, or both, in the title should be removed without affecting any whitespace separating words. The title should display with the excess whitespace removed after a page reload.

### Saving a Page with a Title That Only Contains Whitespace
Given that the user is creating a new page and has entered content into the general content field and has entered a title into the title field that only contains whitespace.
When the user clicks save.
Then the whitespace should be removed, the title should be checked for validity and return as an empty title field. The page should remain unsaved and form validation should alert the user to the missing title without losing the existing unsaved page content.
