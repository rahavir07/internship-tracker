// ==========================================
// Internship Tracker Management System
// script.js
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Internship Tracker Loaded Successfully!");

    // Auto-hide alerts after 3 seconds
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function(alert){

        setTimeout(function(){

            alert.style.transition = "0.5s";
            alert.style.opacity = "0";

            setTimeout(function(){

                alert.remove();

            },500);

        },3000);

    });

    // Confirmation before deleting an application
    const deleteButtons = document.querySelectorAll(".delete-btn");

    deleteButtons.forEach(function(button){

        button.addEventListener("click", function(event){

            const confirmDelete = confirm(
                "Are you sure you want to delete this application?"
            );

            if(!confirmDelete){

                event.preventDefault();

            }

        });

    });

});