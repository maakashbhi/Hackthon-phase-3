# Data Model: Protected Dashboard Page

## Todo Item Entity
Represents a task item displayed on the dashboard with all required properties for visualization.

### Properties
- **id**: number (Unique identifier for the todo)
- **title**: string (Required, max 200 characters)
- **description**: string (Optional, max 500 characters)
- **priority**: 'high' | 'medium' | 'low' (Enum for priority level)
- **dueDate**: Date | null (Optional, date when the task is due)
- **status**: 'pending' | 'completed' (Enum for completion status)
- **createdAt**: Date (Timestamp when the todo was created)
- **updatedAt**: Date (Timestamp when the todo was last updated)

### UI-Specific Properties
- **isOverdue**: boolean (Computed property to determine if due date has passed)
- **priorityColor**: string (Computed property for color-coding: red for high, yellow for medium, green for low)

### Validation Rules
- Title is required and must be less than 200 characters
- Priority must be one of the allowed values ('high', 'medium', 'low')
- Status must be one of the allowed values ('pending', 'completed')
- Due date, if provided, should be a valid date

## Dashboard State
Represents the state of the dashboard UI.

### Properties
- **todos**: TodoItem[] (List of todos to display)
- **isLoading**: boolean (Indicates if data is being loaded)
- **error**: string | null (Error message if there's an issue)
- **isModalOpen**: boolean (Indicates if the add/edit modal is open)
- **editingTodo**: TodoItem | null (The todo currently being edited, if any)

### Computed Properties
- **hasTodos**: boolean (Whether there are any todos to display)
- **pendingCount**: number (Count of pending todos)
- **completedCount**: number (Count of completed todos)
- **overdueCount**: number (Count of overdue todos)

## Form Data Structure
Represents the structure of data for add/edit forms.

### Properties
- **title**: string (Required, min 1, max 200 characters)
- **description**: string (Optional, max 500 characters)
- **priority**: 'high' | 'medium' | 'low' (Required, default 'medium')
- **dueDate**: Date | null (Optional)
- **status**: 'pending' | 'completed' (Required, default 'pending')

### Validation Schema
- Title: Required, min 1 character, max 200 characters
- Description: Optional, max 500 characters
- Priority: Required, must be one of 'high', 'medium', 'low'
- Due Date: Optional, must be a valid date if provided
- Status: Required, must be one of 'pending', 'completed'

## API Response Structure
Defines the expected structure of API responses for todo operations.

### Get Todos Response
```typescript
{
  success: boolean;
  data?: {
    todos: TodoItem[];
  };
  error?: string;
}
```

### Create/Update/Delete Response
```typescript
{
  success: boolean;
  data?: {
    todo: TodoItem;
  };
  error?: string;
}
```

## UI Component States
Defines the various states for UI components on the dashboard.

### Todo Item State
- **normal**: Default state
- **hover**: When mouse hovers over the item
- **selected**: When the item is selected for bulk operations
- **loading**: When an operation is in progress for this item

### Modal State
- **add**: When adding a new todo
- **edit**: When editing an existing todo
- **closed**: When modal is not visible

### Loading State
- **initial**: When first loading the dashboard
- **refresh**: When refreshing the todo list
- **operation**: When performing a specific operation (add, update, delete)