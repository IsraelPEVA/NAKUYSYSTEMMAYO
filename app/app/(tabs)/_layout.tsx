import { Tabs } from 'expo-router';
import { PushBanner } from '../../components/PushBanner';
import { View } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

export default function TabsLayout() {
  const insets = useSafeAreaInsets();
  return (
    <View style={{ flex: 1 }}>
      <PushBanner />
      <Tabs
        screenOptions={{
          headerShown: false,
          tabBarActiveTintColor: '#00e5ff',
          tabBarInactiveTintColor: '#666',
          tabBarLabelStyle: {
            fontSize: 10,
            fontWeight: 'bold',
          },
          tabBarStyle: { 
            backgroundColor: '#0d0d0d',
            borderTopWidth: 0,
            paddingTop: 10,
            height: 65 + insets.bottom,
            paddingBottom: insets.bottom + 5,
          },
        }}>
        <Tabs.Screen
          name="index"
          options={{
            title: 'Inicio',
            tabBarIcon: ({ color }) => <Ionicons name="home" size={24} color={color} />,
          }}
        />
        <Tabs.Screen
          name="historial"
          options={{
            title: 'Historial',
            tabBarIcon: ({ color }) => <Ionicons name="stats-chart" size={24} color={color} />,
          }}
        />
        <Tabs.Screen
          name="acciones"
          options={{
            title: 'Acciones',
            tabBarIcon: ({ color }) => <Ionicons name="list" size={24} color={color} />,
          }}
        />
        <Tabs.Screen
            name="alertas"
            options={{
                title: 'Alertas',
                tabBarIcon: ({ color }) => <Ionicons name="notifications" size={24} color={color} />,
            }}
        />
        <Tabs.Screen
          name="simulacion"
          options={{
            title: 'Simular',
            tabBarIcon: ({ color }) => <Ionicons name="flask" size={24} color={color} />,
          }}
        />
        <Tabs.Screen
          name="ajustes"
          options={{
            href: null,
          }}
        />
      </Tabs>
    </View>
  );
}
