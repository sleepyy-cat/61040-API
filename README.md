# Findful 
Findful transforms your chaotic belongings list into an interactive visualization of your personal space that makes keeping track of your possessions intuitive and easy. 

## Concept: Item

[see original Item concept here](https://github.com/sleepyy-cat/61040-portfolio/blob/main/assignments/assignment2.md)

### Augmented Item Concept

**Concept**: Item [User]

**Purpose**: Provide a comprehensive digital representation of users' individual belongings

**Principle**: Users can create profiles for each of their owned items, with which they store information about the item such as descriptions of the item and categorization of its use(s). Item profiles can be looked up via manual or LLM-assisted search based on user input. 

### Core State
- **Items**: Set of items with owner User, name String, description String (optional), and category String (optional)

### Core Actions
* createItem(user: User, name: String, description: String?, category: String?): (item: Item)
  * **requires:** User exists
  * **effects:** creates and returns new Item belonging to User with name String and optional description and/or category
* deleteItem(item: Item)
  * **requires:** Item exists
  * **effects:** removes Item
* updateItemDetails(item: Item, name: String?, description: String?, category: String?)
  * **requires:** Item exists
  * **effects:** updates Item's name, description, and/or category
* lookupItem(input: String): (items: set of Items)
  * **requires:** input is nonempty
  * **effects:** if an Item with name exactly the same as input, return Item; else, query LLM for input and return all LLM matches

## User Interaction

### Sketches

![UI with LLM Sketch](assignment3image.jpg)

### User Journey

A user wants to look up all of their items related to the word "plushy" to organize their plushy collection. They look up the word "plushy" using the search bar on the home page. Since there are no items with name "plushy", the user gets taken to the LLM prompt page, where they query the LLM for all items related to "plushy". The LLM returns all of the user's items such as "bunny plushy", "cat plushy", and "turtle plushy" which the user is satisfied with, so the user clicks the green checkmark to indicate that their search is complete. If the user had queried "cat plushy" to begin with, then there would be no LLM prompt since there is an exact match to "bunny plushy". On the other hand, if the user had queried "mammal plushy" and the LLM had returned "turtle plushy" in the list, then the user would click the red redo button to return to the LLM prompt page, in order to refine their search results as desired. 

## Test Cases

The application includes five comprehensive test cases (four of which use LLMs):

### 1. Manual Item Lookup
Demonstrates successfully looking up an item if the query is an exact match.

The user prompt is a name of an item that exists (by that exact name) in the user's inventory. The LLM is not called, and the code correctly finds and returns the item via manual search, thus passing the test case. 

```typescript
const user_app = new App();
const detergent = user_app.createItem('Hanna', 'detergent');
const items = await user_app.lookupItem('detergent', llm);
```

### 2. LLM Lookup: Clear-cut Items
Shows AI-powered item lookup with item names containing keyword (but being more than keyword), when all incorrect items have no similarity to user input.

The user prompt is a keyword (plushy), and all items that are expected to be returned contain the name "plushy". There are items that are not supposed to be returned, which have very different names. The LLM successfully picked out the 3 items that had names containing the word "plushy" and returned it, and ignored the irrelevant ones, thus passing the test case. 

```typescript
const user_app = new App();
user_app.createItem('Hanna', 'cat plushy');
user_app.createItem('Hanna', 'dog plushy');
user_app.createItem('Hanna', 'pig plushy');
user_app.createItem('Hanna', 'computer');
user_app.createItem('Hanna', 'desk lamp');
const result_items = await user_app.lookupItem('plushy', llm);
```

### 3. LLM Lookup: Mixed Items
Shows AI-powered item lookup with items exactly matching keyword, when items that are only partial matches shouldn't be returned.

The user prompt is a keyword phrase (mammal plushy), and some items match it exactly, while others don't (they also match "plushy" but not "mammal"). The LLM successfully picked out the 2 items that were mammal plushies and returned them, and ignored the plushies that were not of mammals, thus passing the test case. 

```typescript
const user_app = new App();
const cat = user_app.createItem('Hanna', 'cat plushy');
user_app.createItem('Hanna', 'spider plushy');
const whale = user_app.createItem('Hanna', 'dog plushy');
user_app.createItem('Hanna', 'snake plushy');
const result_items = await user_app.lookupItem('mammal plushy', llm);
```

### 4. LLM Lookup: Typoed Items
Demonstrates LLM item lookup with typoes in user input.

The user prompt is a typoed word (electronics but typoed), and some items are electronics. The LLM successfully decoded the typo and identified the keyword as electronics, and correctly picked out the 2 items that were electronics and returned them, thus passing the test case. 

```typescript
const user_app = new App();
const computer = user_app.createItem('Hanna', 'computer');
user_app.createItem('Hanna', 'cat plushy');
const phone = user_app.createItem('Hanna', 'phone');
user_app.createItem('Hanna', 'hand sanitizer');
user_app.createItem('Hanna', 'photo');
const result_items = await user_app.lookupItem('ecletronisc', llm);
```
### 5. LLM Lookup: Fuzzy Keyword Searches
Demonstrates LLM item lookup with items matching user input semantically but not exact wording.

The user prompt is a word that is a synonym of some of the items (stuffed animal is similar to plushy and pillow) but not exactly. The LLM successfully picked out the 2 items that were synonyms of the user search and returned them, thus passing the test case. 

```typescript
const user_app = new App();
const cat = user_app.createItem('Hanna', 'cat plushy');
user_app.createItem('Hanna', 'lamp');
const dog = user_app.createItem('Hanna', 'dog pillow');
user_app.createItem('Hanna', 'snake cage');
const result_items = await user_app.lookupItem('stuffed animal', llm);
```

### 6. General Review and Prompt Variants
1. An issue I had with the prompt was that the LLM kept hallucinating items that didn't actually exist, even though I told the LLM to stick to the given items list. This happened with all of my test cases. So, I had to add the 
``` typescript
const itemsList = this.items.map(item => 
`"${item.name}": {owner: "${item.owner}", name: "${item.name}", description: "${item.description || ''}", tags: [${(item.tags || []).map(tag => `"${tag}"`).join(', ')}]}`).join('\n');
```
part, along with several iterations of "If no matches are found, return an empty array - don't invent alternatives" and similar phrases. 

2. An issue that I had with the prompt was that the LLM could not identify "ecletronisc" as electronics, which I realized using the typoes test case (4). So, I had to add the "Be flexible with typos, synonyms, and related terms" part to the prompt. 

3. An issue that I had with the prompt was that the LLM didn't return all of the desired items. This happened with all of my test cases. So, I had to add the "Return ALL items that match the user input" part to the prompt. 
  
The LLM still failed with the mammal plushy prompt (test case 3) when I added whale and shark, since the LLM has trouble identifying whether whales and sharks are mammals. I would like to find ways to fix this without hardcoding the mammals part directly into the prompt (since that wouldn't be very modular). 

## Sample Output

```
📅 Final results of LLM search:
success!
found item(s): [cat plushy, dog plushy, pig plushy]
```

## Potential Issues: Validators

### Items were Hallucinated
- This happened at the beginning before I made change 1 (detailed in section 6 of the above part) to the prompt. The LLM returned some items which simply did not exist. Although this was mostly reliably fixed with the prompt change, it still can't be fully trusted because LLMs are not deterministic.
- I added the "console.assert(item_exists, "hallucinated items");" line in the LLM output parser (and determined the item_exists parameter by using a for loop through all of the user's items to see if any of them match each of the LLM generated ones) to ensure that all of the items that the LLM generated actually existed in the user's inventory. 

### Items had Faulty Owners
- This happened occasionally, where the LLM returned some items where the owners were left blank even though the inputted items had owners and the other fields (name, etc.) were correct. 
- I added the check (starting from "if (typeof owner !== 'string' || owner.trim().length === 0)") to make sure that the owner had to be a nonempty string. I did something similar for the item names, but not for description and tags because those could be empty.

### JSON was Malformed
- This happened occasionally, where the LLM returned an incorrectly-formatted JSON, which led to incorrect parsing and results.
- I added the "if (!response.items || !Array.isArray(response.items))" check to make sure that the items field returned by the LLM is a correctly formatted JSON file.  