<concept_spec>
concept Item [User]

purpose
    provide a comprehensive digital representation of users' individual belongings

principle
    users can create profiles for each of their owned items, with which they store information about the item 
    such as descriptions of the item and categorization of its use(s). 
    item profiles can be looked up via manual or LLM-assisted search based on user input. 

state
    a set of Items with
        an owner User
        a name String
        an optional description String
        an optional category String

actions  
    createItem(user: User, name: String, description: String?, category: String?): (item: Item)
        requires: User exists
        effects: creates and returns new Item belonging to User with name String and optional description and/or category
    deleteItem(item: Item)
        requires: Item exists
        effects: removes Item
    updateItemDetails(item: Item, name: String?, description: String?, category: String?)
        requires: Item exists; at least one of name, description, and category exists
        effects: updates Item's name, description, and/or category
    lookupItem(input: String): (items: set of Items)
        requires: input is nonempty
        effects: if an Item with name exactly the same as input, return Item; else, query LLM for input and return all LLM matches
    
</concept_spec>