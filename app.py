import streamlit as st
import datetime
from calculator import calculate_days_info

def main():
    st.set_page_config(page_title="10000 Days Birthday Calculator", page_icon="🎉")
    
    st.title("10000 Days Birthday Calculator")
    
    st.write("Calculate how many days you have lived and find out when your milestone day birthdays are!")
    
    # Input field for Date of Birth
    dob_input = st.date_input(
        "Enter your Date of Birth:",
        value=datetime.date(2000, 1, 1),
        min_value=datetime.date(1900, 1, 1),
        max_value=datetime.date.today()
    )
    
    # Calculate button
    if st.button("Calculate"):
        if dob_input:
            # Process the input using our calculator logic
            dob_str = dob_input.strftime("%d/%m/%Y")
            result = calculate_days_info(dob_str)
            
            if result.get("error"):
                st.error(result["error"])
            else:
                st.subheader("Your Results:")
                
                # Using markdown and clear formatting
                st.markdown(f"Days old: {result['days_old']}")
                st.markdown(f"Days on earth: {result['days_on_earth']}")
                
                st.markdown("") # Empty line for space
                
                # Display milestone birthdays
                for ms, date_str in result['milestone_dates'].items():
                    st.markdown(f"Date of {ms} day birthday: {date_str}")
                    
                st.markdown("") # Empty line for space
                
                st.markdown(f"Date now: {result['date_now']}")
        else:
            st.warning("Please enter a date of birth to calculate.")

if __name__ == "__main__":
    main()
