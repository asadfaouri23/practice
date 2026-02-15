// Switch to database
db = db.getSiblingDB("task4");

// Insert sample users
db.new.insertMany([
    {
        name: "Asad",
        role: "Intern"
    },
    {
        name: "Sara",
        role: "HR"
    },
    {
        name: "Ali",
        role: "Admin"
    }
]);
