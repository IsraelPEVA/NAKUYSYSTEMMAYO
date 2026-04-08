import { Tabs } from 'expo-router';

export default function TabsLayout() {
  return (
    <Tabs
      screenOptions={{
        headerShown: false,
        tabBarActiveTintColor: '#00e5ff',
        tabBarStyle: { backgroundColor: '#0d0d0d' },
      }}>
      <Tabs.Screen
        name="index"
        options={{
          title: 'Home',
        }}
      />
      <Tabs.Screen
        name="login"
        options={{
          title: 'Login',
          href: null,
        }}
      />
    </Tabs>
  );
}
