// MongoDB initialization script
db = db.getSiblingDB('fullstack_app');

// Create a sample user collection with a document
db.users.insertOne({
  username: "admin",
  email: "admin@example.com",
  created_at: new Date(),
  status: "active"
});

// Create indexes
db.users.createIndex({ "username": 1 }, { unique: true });
db.users.createIndex({ "email": 1 }, { unique: true });

print("Database initialized successfully");
