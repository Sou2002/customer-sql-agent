CREATE SCHEMA IF NOT EXISTS public;

CREATE TABLE IF NOT EXISTS public.customer (
    customer_id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY
        (START WITH 1 INCREMENT BY 1),
    name TEXT,
    gender TEXT,
    location TEXT
);

INSERT INTO public.customer (name, gender, location) VALUES
('Aarav Sharma', 'Male', 'Mumbai'),
('Priya Patel', 'Female', 'Delhi'),
('Rohan Mehta', 'Male', 'Bangalore'),
('Ananya Singh', 'Female', 'Hyderabad'),
('Vikram Nair', 'Male', 'Chennai'),
('Deepika Reddy', 'Female', 'Kolkata'),
('Arjun Gupta', 'Male', 'Mumbai'),
('Kavya Iyer', 'Female', 'Bangalore'),
('Siddharth Joshi', 'Male', 'Delhi'),
('Meera Krishnan', 'Female', 'Chennai'),
('Aditya Bose', 'Male', 'Kolkata'),
('Shreya Verma', 'Female', 'Hyderabad'),
('Karan Malhotra', 'Male', 'Mumbai'),
('Pooja Desai', 'Female', 'Bangalore'),
('Rahul Rao', 'Male', 'Delhi'),
('Sneha Pillai', 'Female', 'Chennai'),
('Nikhil Saxena', 'Male', 'Kolkata'),
('Divya Chaudhary', 'Female', 'Mumbai'),
('Manish Kumar', 'Male', 'Hyderabad'),
('Riya Bajaj', 'Female', 'Bangalore'),
('Tanveer Ahmed', 'Male', 'Delhi'),
('Ishaan Kapoor', 'Male', 'Kolkata');